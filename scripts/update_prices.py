import json
import os
import re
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
    "LineageSupportGems",
    "SoulCores",
    "Runes",
    "Idols",
    "Jewels",
    "UniqueJewels",
]

STASH_ITEM_TYPES = [
    "UniqueAccessory",
    "UniqueAccessories",
    "UniqueWeapon",
    "UniqueWeapons",
    "UniqueArmour",
    "UniqueArmours",
    "UniqueJewel",
    "UniqueJewels",
    "Jewel",
    "Jewels",
    "UniqueFlask",
    "UniqueFlasks",
    "UniqueRelic",
    "UniqueRelics",
    "UniqueCharm",
    "UniqueCharms",
    "TimeLostJewel",
    "TimeLostJewels",
]

ITEM_TARGETS: dict[str, list[str]] = {
    "r1": ["veilpiercer"],
    "r2": ["sadist's mercy", "sadists-mercy"],
    "r3": ["the auspex", "the-auspex"],
    "r4": ["horror's flight", "horrors-flight"],
    "r5": ["the raven's flock", "the-ravens-flock"],
    "r6": ["split personality", "split-personality"],
    "r7": ["tangmazu's thurible", "tangmazus-thurible"],
    "r8": ["trickster's shard", "tricksters-shard"],
    "r9": ["raven-touched shard", "raven-touched-shard"],
}

ENTRY_ALIASES = ["raven's reflection", "ravens-reflection"]


def norm(text: str) -> str:
    s = str(text or "").lower().strip()
    s = s.replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def fetch_json(url: str) -> dict | list | None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "poe2-boss-calc/1.0 (https://github.com/murov2112-wq/poe2-boss-calc)",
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


def pick_number(row: dict, keys: tuple[str, ...]) -> float | None:
    for k in keys:
        v = row.get(k)
        if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
            return float(v)
    return None


def extract_core(payload: dict | list | None) -> tuple[str, dict[str, float]]:
    primary = "divine"
    rates: dict[str, float] = {}
    if isinstance(payload, dict):
        core = payload.get("core")
        if isinstance(core, dict):
            if isinstance(core.get("primary"), str) and core["primary"].strip():
                primary = core["primary"].strip().lower()
            raw_rates = core.get("rates")
            if isinstance(raw_rates, dict):
                for k, v in raw_rates.items():
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
                        rates[str(k).lower()] = float(v)
    return primary, rates


def extract_lines(payload: dict | list | None) -> list[dict]:
    if isinstance(payload, list):
        return [r for r in payload if isinstance(r, dict)]
    if isinstance(payload, dict):
        lines = payload.get("lines")
        if isinstance(lines, list):
            return [r for r in lines if isinstance(r, dict)]
    return []


def row_to_div_and_chaos(
    row: dict,
    core_primary: str,
    div_rate: float,
) -> tuple[float, float] | None:
    pv = pick_number(row, ("primaryValue", "value"))
    if pv is not None:
        if core_primary in ("divine", "divine-orb"):
            return pv, pv * div_rate
        if core_primary in ("chaos", "chaos-orb"):
            return pv / div_rate, pv

    dv = pick_number(row, ("divineValue",))
    if dv is not None:
        return dv, dv * div_rate

    cv = pick_number(row, ("chaosValue",))
    if cv is not None:
        return cv / div_rate, cv

    return None


def format_price(div_val: float, chaos_val: float) -> dict:
    if div_val >= 1.0:
        return {"price": round(div_val, 2), "curr": "div"}
    return {"price": round(chaos_val, 1), "curr": "chaos"}


def match_target(row: dict, alias_norms: set[str], id_to_name: dict[str, str]) -> bool:
    candidates = [
        row.get("name"),
        row.get("id"),
        row.get("detailsId"),
        id_to_name.get(str(row.get("id") or "")),
    ]
    for raw in candidates:
        n = norm(raw)
        if not n:
            continue
        if n in alias_norms:
            return True
        for a in alias_norms:
            if n.startswith(a + "-"):
                return True
    return False


def stash_sort_key(entry: tuple[dict, str]) -> tuple:
    row, _ = entry
    base = str(row.get("baseType") or "").lower()
    is_foil = 1 if row.get("itemClass") == 9 else 0
    is_corrupted = 1 if row.get("corrupted") else 0
    is_special = 1 if ("runemastered" in base or row.get("mutatedModifiers")) else 0
    listings = int(row.get("listingCount") or 0)
    return (is_foil, is_corrupted, is_special, -listings)


def main() -> None:
    prev = load_existing()
    prev_div = pick_number(prev, ("divRate",))

    matched_league: str | None = None
    exchange_entries: list[tuple[dict, str, dict[str, str]]] = []
    stash_entries: list[tuple[dict, str]] = []
    core_rates: dict[str, float] = {}
    exchange_by_id: dict[str, tuple[dict, str]] = {}
    stash_types_ok: dict[str, int] = {}

    for league in LEAGUE_CANDIDATES:
        q_league = urllib.parse.quote_plus(league)
        got_any = False

        for entity_type in EXCHANGE_TYPES:
            url = (
                "https://poe.ninja/poe2/api/economy/exchange/current/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            core_rates.update(rates)

            id_to_name: dict[str, str] = {}
            if isinstance(data, dict) and isinstance(data.get("items"), list):
                for meta in data["items"]:
                    if isinstance(meta, dict) and meta.get("id") and meta.get("name"):
                        id_to_name[str(meta["id"])] = str(meta["name"])

            for row in lines:
                exchange_entries.append((row, primary, id_to_name))
                rid = norm(row.get("id") or row.get("name"))
                if rid:
                    exchange_by_id[rid] = (row, primary)

        seen_stash_ids: set[str] = set()
        for entity_type in STASH_ITEM_TYPES:
            url = (
                "https://poe.ninja/poe2/api/economy/stash/current/item/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            stash_types_ok[f"{entity_type}({primary})"] = len(lines)
            for k, v in rates.items():
                core_rates.setdefault(k, v)

            for row in lines:
                dedup_key = f"{row.get('id')}|{row.get('detailsId')}|{row.get('corrupted')}"
                if dedup_key not in seen_stash_ids:
                    seen_stash_ids.add(dedup_key)
                    stash_entries.append((row, primary))

        if got_any:
            matched_league = league
            break

    live_div_rate: float | None = None
    if "chaos" in core_rates and core_rates["chaos"] > 1.0:
        live_div_rate = core_rates["chaos"]
    elif "chaos" in exchange_by_id:
        chaos_row, _ = exchange_by_id["chaos"]
        raw_c = pick_number(chaos_row, ("primaryValue", "value"))
        if raw_c and 0 < raw_c < 1.0:
            live_div_rate = 1.0 / raw_c

    if live_div_rate and live_div_rate > 1.0:
        div_rate = round(live_div_rate, 2)
    else:
        div_rate = prev_div if (prev_div and prev_div > 1.0) else 20.0
        print("WARNING: live divRate not found, keeping previous value")

    entry_cost = prev.get("entryCost", 3.6)
    entry_curr = prev.get("entryCurr", "div")
    entry_norms = {norm(a) for a in ENTRY_ALIASES}
    for row, primary, id_to_name in exchange_entries:
        if match_target(row, entry_norms, id_to_name):
            pair = row_to_div_and_chaos(row, primary, div_rate)
            if pair:
                fmt = format_price(pair[0], pair[1])
                entry_cost = fmt["price"]
                entry_curr = fmt["curr"]
                print(f"[entry] Raven's Reflection -> {entry_cost} {entry_curr}")
                break

    prices: dict[str, dict] = {}
    debug_r4 = None
    for item_key, aliases in ITEM_TARGETS.items():
        alias_norms = {norm(a) for a in aliases}
        found_pair: tuple[float, float] | None = None
        source_tag = ""

        for row, primary, id_to_name in exchange_entries:
            if match_target(row, alias_norms, id_to_name):
                found_pair = row_to_div_and_chaos(row, primary, div_rate)
                source_tag = f"exchange:{row.get('id')}"
                break

        if found_pair is None:
            matched_stash = [
                (row, primary)
                for row, primary in stash_entries
                if match_target(row, alias_norms, {})
            ]
            if matched_stash:
                matched_stash.sort(key=stash_sort_key)
                best_row, best_primary = matched_stash[0]
                if item_key == "r4":
                    debug_r4 = {
                        "primary": best_primary,
                        "pv": best_row.get("primaryValue"),
                        "cv": best_row.get("chaosValue"),
                        "dv": best_row.get("divineValue"),
                        "count": len(matched_stash),
                        "variants": [
                            (r.get("detailsId"), r.get("primaryValue"), r.get("chaosValue"), r.get("divineValue"), r.get("mutatedModifiers"))
                            for r, _ in matched_stash[:4]
                        ],
                    }
                found_pair = row_to_div_and_chaos(best_row, best_primary, div_rate)
                source_tag = f"stash:{best_row.get('detailsId') or best_row.get('name')}"

        if found_pair:
            prices[item_key] = format_price(found_pair[0], found_pair[1])
            print(f"[{item_key}] {prices[item_key]['price']} {prices[item_key]['curr']} ({source_tag})")

    print("STASH_TYPES_OK:", stash_types_ok)
    if debug_r4:
        print("DEBUG_R4:", json.dumps(debug_r4, ensure_ascii=False))
    if "r6" not in prices:
        split_hits = [
            row.get("detailsId") or row.get("name") or row.get("id")
            for row, _ in stash_entries
            if "split" in norm(row.get("name")) or "split" in norm(row.get("detailsId"))
        ]
        print("DEBUG_SPLIT_HITS:", split_hits[:10])

    prev_prices = prev.get("prices")
    if isinstance(prev_prices, dict):
        for k, v in prev_prices.items():
            if k not in prices and isinstance(v, dict) and "price" in v and "curr" in v:
                prices[k] = v

    payload = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "league": matched_league or LEAGUE_CANDIDATES[0],
        "divRate": div_rate,
        "entryCost": entry_cost,
        "entryCurr": entry_curr,
        "prices": prices,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"DONE league={payload['league']} divRate={div_rate} "
        f"entry={entry_cost} {entry_curr} "
        f"exchange_rows={len(exchange_entries)} stash_rows={len(stash_entries)} "
        f"matched_items={len(prices)}/9"
    )


if __name__ == "__main__":
    main()
