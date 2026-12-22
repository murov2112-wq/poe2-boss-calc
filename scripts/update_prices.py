import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT_PATH = Path("data/prices.json")

LEAGUE_CANDIDATES = [
    x.strip()
    for x in os.environ.get(
        "POE2_LEAGUES",
        "Conquerors of Wraeclast,Standard",
    ).split(",")
    if x.strip()
]

EXCHANGE_TYPES = [
    "Currency",
    "Fragments",
    "Omens",
    "Essences",
    "Runes",
    "SoulCores",
    "Relics",
    "UniqueJewel",
    "UniqueWeapon",
    "UniqueArmour",
    "UniqueAccessory",
    "UniqueFlask",
]

ITEM_ALIASES: dict[str, list[str]] = {
    "divine": ["divine", "divine-orb"],
    "exalted": ["exalted", "exalted-orb"],
    "chaos": ["chaos", "chaos-orb"],
    "hinekora_lock": ["hinekora-lock", "hinekora's-lock"],
    "audience_with_the_king": ["an-audience-with-the-king"],
    "call_of_the_shadows": ["call-of-the-shadows"],
    "kulemaks_invitation": ["kulemaks-invitation"],
    "against_the_darkness": ["against-the-darkness"],
    "fracturing_orb": ["fracturing-orb"],
    "annul": ["annul", "orb-of-annulment"],
}


def fetch_json(url: str) -> dict | list | None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json, text/plain, */*",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw)
    except urllib.error.HTTPError as e:
        if e.code != 404:
            print(f"[http {e.code}] {url}")
    except Exception as e:
        print(f"[err] {url}: {e}")
    return None


def load_existing() -> dict:
    if OUT_PATH.exists():
        try:
            data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {
        "divRate": None,
        "entryCost": 3.6,
        "entryCurr": "div",
        "prices": {},
    }


def extract_rows(payload: dict | list | None) -> list[dict]:
    if isinstance(payload, list):
        return [r for r in payload if isinstance(r, dict)]
    if isinstance(payload, dict):
        for key in ("lines", "items", "data", "economyData"):
            val = payload.get(key)
            if isinstance(val, list):
                return [r for r in val if isinstance(r, dict)]
    return []


def pick_number(row: dict, keys: tuple[str, ...]) -> float | None:
    for k in keys:
        v = row.get(k)
        if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
            return float(v)
    return None


def main() -> None:
    prev = load_existing()
    prev_div = pick_number(prev, ("divRate",))

    matched_league: str | None = None
    rows_by_id: dict[str, dict] = {}
    rates_map: dict[str, float] = {}

    for league in LEAGUE_CANDIDATES:
        q_league = urllib.parse.quote_plus(league)
        league_rows: list[dict] = []

        for entity_type in EXCHANGE_TYPES:
            url = (
                "https://poe.ninja/poe2/api/economy/exchange/current/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data = fetch_json(url)
            if isinstance(data, dict) and isinstance(data.get("rates"), dict):
                for k, v in data["rates"].items():
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
                        rates_map[str(k).lower()] = float(v)

            rows = extract_rows(data)
            if rows:
                league_rows.extend(rows)

        if not league_rows:
            continue

        matched_league = league
        for row in league_rows:
            row_id = str(row.get("id") or row.get("name") or "").strip().lower()
            if row_id:
                rows_by_id[row_id] = row
        break

    debug_rows = {
        k: rows_by_id[k]
        for k in ("chaos", "chaos-orb", "divine", "divine-orb", "exalted", "exalted-orb")
        if k in rows_by_id
    }

    live_div_rate: float | None = None

    chaos_r = rates_map.get("chaos") or rates_map.get("chaos-orb")
    div_r = rates_map.get("divine") or rates_map.get("divine-orb")
    if chaos_r and div_r and chaos_r > 0:
        ratio = div_r / chaos_r
        live_div_rate = ratio if ratio >= 1.0 else (1.0 / ratio)

    if live_div_rate is None:
        chaos_row = rows_by_id.get("chaos") or rows_by_id.get("chaos-orb")
        div_row = rows_by_id.get("divine") or rows_by_id.get("divine-orb")

        if chaos_row and str(chaos_row.get("maxVolumeCurrency") or "").lower() == "divine":
            c_val = pick_number(chaos_row, ("primaryValue", "value"))
            if c_val and 0 < c_val < 1.0:
                live_div_rate = 1.0 / c_val
        elif div_row and str(div_row.get("maxVolumeCurrency") or "").lower() == "chaos":
            d_val = pick_number(div_row, ("primaryValue", "chaosValue", "value"))
            if d_val and d_val > 1.0:
                live_div_rate = d_val

    print("DEBUG_RATES_KEYS:", list(rates_map.items())[:15])
    print("DEBUG_CURRENCY_ROWS:", json.dumps(debug_rows, ensure_ascii=False))

    if live_div_rate and live_div_rate > 1.0:
        div_rate = round(live_div_rate, 2)
    else:
        div_rate = prev_div
        print("WARNING: could not compute live divRate from poe.ninja; keeping previous value.")

    prices: dict[str, dict[str, float]] = {}
    for out_key, aliases in ITEM_ALIASES.items():
        row = None
        for alias in aliases:
            if alias.lower() in rows_by_id:
                row = rows_by_id[alias.lower()]
                break
        if not row:
            continue

        val = pick_number(row, ("primaryValue", "chaosValue", "divineValue", "value"))
        if not val:
            continue

        curr = str(row.get("maxVolumeCurrency") or "chaos").lower()
        if curr == "divine":
            div_val = round(val, 4)
            chaos_val = round(val * div_rate, 2) if div_rate else 0.0
        else:
            chaos_val = round(val, 2)
            div_val = round(val / div_rate, 4) if (div_rate and div_rate > 0) else 0.0

        prices[out_key] = {
            "chaos": chaos_val,
            "div": div_val,
        }

    prev_prices = prev.get("prices")
    if isinstance(prev_prices, dict):
        for k, v in prev_prices.items():
            if k not in prices and isinstance(v, dict):
                prices[k] = v

    payload = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "league": matched_league or LEAGUE_CANDIDATES[0],
        "divRate": div_rate,
        "entryCost": prev.get("entryCost", 3.6),
        "entryCurr": prev.get("entryCurr", "div"),
        "prices": prices,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"league={payload['league']} divRate={div_rate} "
        f"total_rows={len(rows_by_id)} matched_keys={len(prices)}"
    )


if __name__ == "__main__":
    main()
