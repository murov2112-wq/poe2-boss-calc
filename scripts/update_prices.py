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

CURRENCY_TYPES = ["Currency", "Fragments"]
ITEM_TYPES = [
    "UniqueJewel",
    "UniqueWeapon",
    "UniqueArmour",
    "UniqueAccessory",
    "UniqueFlask",
    "Relics",
    "Unique",
    "Relic",
]

# Ключи из калькулятора -> возможные id/name/slug с poe.ninja (в нижнем регистре)
ITEM_ALIASES: dict[str, list[str]] = {
    # Заполним, как только сверим ключи в index.html и sample_row из лога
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
        "divRate": 20,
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
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            if v > 0:
                return float(v)
    return None


def build_urls(league: str, entity_type: str) -> list[str]:
    q_league = urllib.parse.quote_plus(league)
    base_ex = "https://poe.ninja/poe2/api/economy/exchange/current/overview"
    base_st = "https://poe.ninja/poe2/api/economy/stash/current/overview"
    return [
        f"{base_ex}?league={q_league}&type={entity_type}",
        f"{base_st}?league={q_league}&type={entity_type}",
    ]


def main() -> None:
    prev = load_existing()
    prices: dict[str, float] = {}
    raw_prev_prices = prev.get("prices")
    if isinstance(raw_prev_prices, dict):
        for k, v in raw_prev_prices.items():
            if isinstance(v, (int, float)) and v > 0:
                prices[str(k)] = float(v)

    prev_div_rate = pick_number(prev, ("divRate",))
    div_rate = prev_div_rate if (prev_div_rate and prev_div_rate > 1.0) else 20.0

    matched_league: str | None = None
    seen_names: list[str] = []
    found_by_alias: dict[str, float] = {}
    sample_currency_row: dict | None = None
    rates_map: dict | None = None

    for league in LEAGUE_CANDIDATES:
        league_rows: list[dict] = []

        for entity_type in CURRENCY_TYPES + ITEM_TYPES:
            for url in build_urls(league, entity_type):
                data = fetch_json(url)
                if isinstance(data, dict) and isinstance(data.get("rates"), dict) and not rates_map:
                    rates_map = data["rates"]
                rows = extract_rows(data)
                if rows:
                    if entity_type in CURRENCY_TYPES and sample_currency_row is None:
                        sample_currency_row = rows[0]
                    league_rows.extend(rows)
                    break

        if not league_rows:
            continue

        matched_league = league
        for row in league_rows:
            name = str(
                row.get("id")
                or row.get("name")
                or row.get("detailsId")
                or ""
            ).strip()
            if not name:
                continue
            seen_names.append(name)
            low = name.lower()

            if low in ("divine", "divine-orb", "divine orb"):
                val = pick_number(row, ("chaosValue", "primaryValue", "value"))
                if val and val > 1.0:
                    div_rate = val

            for out_key, aliases in ITEM_ALIASES.items():
                alias_lows = {a.lower() for a in aliases}
                if low in alias_lows:
                    val = pick_number(
                        row,
                        ("chaosValue", "divineValue", "primaryValue", "exaltedValue"),
                    )
                    if val:
                        found_by_alias[out_key] = val
        break

    # Если в ответе есть rates (например chaos -> divine), пробуем вытащить курс оттуда
    if isinstance(rates_map, dict) and div_rate <= 1.0:
        for k in ("divine", "divine-orb"):
            v = rates_map.get(k)
            if isinstance(v, (int, float)) and v > 0:
                div_rate = float(v) if v >= 1 else round(1.0 / float(v), 2)
                break

    for k, v in found_by_alias.items():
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

    unique_names = sorted(set(seen_names))
    print(
        f"league={payload['league']} divRate={div_rate} "
        f"total_items_seen={len(unique_names)} matched={len(found_by_alias)}"
    )
    if sample_currency_row:
        print("sample_currency_row:", json.dumps(sample_currency_row, ensure_ascii=False)[:400])
    if isinstance(rates_map, dict):
        print("rates_keys_sample:", list(rates_map.items())[:10])
    print("sample_names:", unique_names[:40])


if __name__ == "__main__":
    main()
