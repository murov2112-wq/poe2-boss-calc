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
]

# Сюда впишем ключи из твоего калькулятора и названия с poe.ninja
ITEM_ALIASES: dict[str, list[str]] = {
    # "split_personality": ["Split Personality"],
    # "horrors_flight": ["Horror's Flight"],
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
    base = "https://poe.ninja/poe2/api/economy/exchange/current/overview"
    return [
        f"{base}?league={q_league}&type={entity_type}",
        f"https://poe.ninja/poe2/api/economy/stash/current/overview?league={q_league}&type={entity_type}",
    ]


def main() -> None:
    prev = load_existing()
    prices: dict[str, float] = {}
    raw_prev_prices = prev.get("prices")
    if isinstance(raw_prev_prices, dict):
        for k, v in raw_prev_prices.items():
            if isinstance(v, (int, float)) and v > 0:
                prices[str(k)] = float(v)

    div_rate = pick_number(prev, ("divRate",)) or 20.0
    matched_league: str | None = None
    seen_names: list[str] = []
    found_by_alias: dict[str, float] = {}

    for league in LEAGUE_CANDIDATES:
        league_rows: list[dict] = []

        for entity_type in CURRENCY_TYPES + ITEM_TYPES:
            for url in build_urls(league, entity_type):
                data = fetch_json(url)
                rows = extract_rows(data)
                if rows:
                    league_rows.extend(rows)
                    break

        if not league_rows:
            continue

        matched_league = league
        for row in league_rows:
            name = str(
                row.get("name")
                or row.get("detailsId")
                or row.get("id")
                or ""
            ).strip()
            if not name:
                continue
            seen_names.append(name)
            low = name.lower()

            if low in ("divine orb", "divine"):
                val = pick_number(row, ("chaosValue", "primaryValue", "value"))
                if val:
                    div_rate = val

            for out_key, aliases in ITEM_ALIASES.items():
                alias_lows = {a.lower() for a in aliases}
                if low in alias_lows:
                    val = pick_number(row, ("chaosValue", "divineValue", "primaryValue", "exaltedValue"))
                    if val:
                        found_by_alias[out_key] = val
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
    if unique_names:
        print("sample_names:", unique_names[:40])
    else:
        print("WARNING: 0 rows returned.")


if __name__ == "__main__":
    main()
