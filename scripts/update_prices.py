from __future__ import annotations

import json
import os
import re
import statistics
import sys
import time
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

USER_AGENT = os.environ.get(
    "POE2_USER_AGENT",
    "OAuth poe2-boss-calc/1.5 (contact: murov2112-wq@github)",
)
POESESSID = os.environ.get("POESESSID", "").strip()
ENABLE_TRADE2 = os.environ.get("POE2_DISABLE_TRADE", "").strip() not in ("1", "true", "yes")
TRADE2_DELAY_SEC = float(os.environ.get("POE2_TRADE_DELAY", "2.8"))
TRADE2_BASE_URL = os.environ.get("POE2_TRADE_BASE", "https://www.pathofexile.com").rstrip("/")

EXCHANGE_TYPES = [
    "Currency",
    "Fragments",
    "LineageSupportGems",
    "SoulCores",
    "Runes",
    "Idols",
]

STASH_ITEM_TYPES = [
    "UniqueAccessories",
    "UniqueWeapons",
    "UniqueArmours",
    "UniqueJewels",
]

ENTRY_TARGETS: dict[str, dict[str, list[str]]] = {
    "tangmazu": {
        "ef_tang_1": ["raven's reflection", "ravens-reflection"],
    },
    "arbiter": {
        "ef_arb_1": ["ancient crisis fragment", "ancient-crisis-fragment"],
        "ef_arb_2": ["faded crisis fragment", "faded-crisis-fragment"],
        "ef_arb_3": ["weathered crisis fragment", "weathered-crisis-fragment"],
    },
}

ITEM_TARGETS: dict[str, list[str]] = {
    # Tangmazu, The Raven Trickster
    "r1": ["veilpiercer"],
    "r2": ["sadist's mercy", "sadists-mercy"],
    "r3": ["the auspex", "the-auspex"],
    "r4": ["horror's flight", "horrors-flight"],
    "r5": ["the raven's flock", "the-ravens-flock"],
    "r6": ["split personality", "split-personality"],
    "r7": ["tangmazu's thurible", "tangmazus-thurible"],
    "r8": ["trickster's shard", "tricksters-shard"],
    "r9": ["raven-touched shard", "raven-touched-shard"],
    # The Arbiter of Ash (Uber Lv 84 drops)
    "a1": ["prism of belief", "prism-of-belief"],
    "a2": ["morior invictus", "morior-invictus"],
    "a3": ["sacred flame", "sacred-flame"],
    "a4": ["solus ipse", "solus-ipse"],
    "a5": ["ab aeterno", "ab-aeterno"],
    "a6": ["sine aequo", "sine-aequo"],
    "a7": ["arbiter's ignition", "arbiters-ignition"],
    "a8": ["the arbiter's reliquary key", "the-arbiters-reliquary-key"],
}

# All 12 boss uniques fetched directly from official PoE 2 Trade API as Unidentified (identified: false).
# Priority order: 4 high-value gamble drops first, then remaining Arbiter & Raven uniques.
# If a low-tier unique has 0 Unidentified listings on trade, fallback_clean=True falls back to clean uncorrupted listings.
# Currency Exchange items (fragments, shards, lineage gems, reliquary key) remain on poe.ninja Exchange.
TRADE2_ITEM_TARGETS: dict[str, dict] = {
    # --- High-value Unidentified gamble drops (strictly Unid, never overwrite cached Unid with identified) ---
    "r6": {
        "name": "Split Personality",
        "type": "Ruby",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "r4": {
        "name": "Horror's Flight",
        "type": "Engraved Bracers",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": False,
    },
    "a1": {
        "name": "Prism of Belief",
        "type": "Diamond",
        "identified": False,
        "corrupted": None,
        "ilvl_min": 84,
        "fallback_clean": False,
    },
    "a2": {
        "name": "Morior Invictus",
        "type": "Grand Regalia",
        "identified": False,
        "corrupted": None,
        "ilvl_min": 84,
        "fallback_clean": False,
    },
    # --- Arbiter of Ash remaining uniques (Unidentified first, clean fallback if 0 unid listings) ---
    "a3": {
        "name": "Sacred Flame",
        "type": "Shrine Sceptre",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "a6": {
        "name": "Sine Aequo",
        "type": "Grand Manchettes",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "a4": {
        "name": "Solus Ipse",
        "type": "Grand Visage",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "a5": {
        "name": "Ab Aeterno",
        "type": "Grand Cuisses",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    # --- The Raven Trickster remaining uniques (Unidentified first, clean fallback if 0 unid listings) ---
    "r3": {
        "name": "The Auspex",
        "type": "Exquisite Vest",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "r5": {
        "name": "The Raven's Flock",
        "type": "Perching Staff",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "r1": {
        "name": "Veilpiercer",
        "type": "Amethyst Ring",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
    "r2": {
        "name": "Sadist's Mercy",
        "type": "Flanged Mace",
        "identified": False,
        "corrupted": None,
        "ilvl_min": None,
        "fallback_clean": True,
    },
}

# Informational variant price-checks (displayed next to variants in UI, NOT counted toward EV/profit).
TRADE2_VARIANT_TARGETS: dict[str, dict] = {
    # Split Personality starting point variants
    "sp_shadow": {
        "stats_filters": [{"id": "explicit.stat_2218479786"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_ranger": {
        "stats_filters": [{"id": "explicit.stat_3116298775"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_warrior": {
        "stats_filters": [{"id": "explicit.stat_1359862146"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_sorceress": {
        "stats_filters": [{"id": "explicit.stat_3359496001"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_mercenary": {
        "stats_filters": [{"id": "explicit.stat_738592688"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    "sp_templar": {
        "stats_filters": [{"id": "explicit.stat_1688294122"}],
        "identified": None,
        "corrupted": None,
        "ilvl_min": None,
    },
    # Raven-Touched variants (uncorrupted)
    "hf_raven": {
        "name": "Horror's Flight",
        "type": "Engraved Bracers",
        "stats_filters": [{"id": "explicit.stat_3198163869"}],
        "identified": None,
        "corrupted": False,
        "ilvl_min": None,
    },
    "rf_raven": {
        "name": "The Raven's Flock",
        "type": "Perching Staff",
        "stats_filters": [{"id": "explicit.stat_3198163869"}],
        "identified": None,
        "corrupted": False,
        "ilvl_min": None,
    },
}

TRADE_CURRENCY_ALIASES: dict[str, list[str]] = {
    "divine": ["divine", "divine-orb"],
    "div": ["divine", "divine-orb"],
    "chaos": ["chaos", "chaos-orb"],
    "exalted": ["exalted", "exalted-orb"],
    "exalt": ["exalted", "exalted-orb"],
    "annul": ["annul", "orb-of-annulment"],
    "alch": ["alch", "alchemy", "orb-of-alchemy"],
    "vaal": ["vaal", "vaal-orb"],
    "regal": ["regal", "regal-orb"],
    "chance": ["chance", "orb-of-chance"],
    "mirror": ["mirror", "mirror-of-kalandra"],
    "transmute": ["transmute", "orb-of-transmutation"],
    "aug": ["aug", "orb-of-augmentation"],
    "gcp": ["gcp", "gemcutters-prism"],
    "artificers": ["artificers", "artificers-orb"],
}


def norm(text: str) -> str:
    s = str(text or "").lower().strip()
    s = s.replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def build_headers(is_trade2: bool = False, is_post: bool = False) -> dict[str, str]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json, text/plain, */*",
    }
    if is_post:
        headers["Content-Type"] = "application/json"
    if is_trade2 and POESESSID:
        headers["Cookie"] = f"POESESSID={POESESSID}"
    return headers


def calc_rate_limit_wait(headers) -> float:
    """Inspect GGG X-Rate-Limit-* headers and return a safe pause in seconds."""
    if not headers:
        return 0.0
    wait = 0.0
    for limit_hdr, state_hdr in (
        ("X-Rate-Limit-Ip", "X-Rate-Limit-Ip-State"),
        ("X-Rate-Limit-Account", "X-Rate-Limit-Account-State"),
    ):
        lim_raw = headers.get(limit_hdr) or ""
        st_raw = headers.get(state_hdr) or ""
        if not lim_raw or not st_raw:
            continue
        lim_parts = [p.strip() for p in lim_raw.split(",") if p.strip()]
        st_parts = [p.strip() for p in st_raw.split(",") if p.strip()]
        for lp, sp in zip(lim_parts, st_parts):
            try:
                max_hits, period, _ = (int(x) for x in lp.split(":")[:3])
                cur_hits, _, active_penalty = (int(x) for x in sp.split(":")[:3])
                if active_penalty > 0:
                    wait = max(wait, min(float(active_penalty) + 1.0, 30.0))
                elif cur_hits >= max_hits:
                    wait = max(wait, min(float(period) + 1.0, 25.0))
                elif cur_hits >= max_hits - 1:
                    pace = float(period) / max(max_hits, 1)
                    wait = max(wait, min(max(pace + 1.5, 4.0), 15.0))
            except Exception:
                continue
    return wait


def fetch_json(
    url: str,
    data: dict | None = None,
    is_trade2: bool = False,
) -> tuple[dict | list | None, int | None, float]:
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        headers=build_headers(is_trade2=is_trade2, is_post=(data is not None)),
        method="POST" if data is not None else "GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            rl_wait = calc_rate_limit_wait(resp.headers) if is_trade2 else 0.0
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
            return payload, resp.status, rl_wait
    except urllib.error.HTTPError as e:
        if e.code == 429 and is_trade2:
            retry_after = float(e.headers.get("Retry-After") or 8)
            wait_s = min(max(retry_after, 3.0), 30.0)
            print(f"[trade2 429] sleeping {wait_s:.1f}s before retry: {url}")
            time.sleep(wait_s)
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    rl_wait = calc_rate_limit_wait(resp.headers)
                    payload = json.loads(resp.read().decode("utf-8", errors="replace"))
                    return payload, resp.status, rl_wait
            except urllib.error.HTTPError as e2:
                print(f"[http {e2.code}] {url}")
                return None, e2.code, 0.0
            except Exception as e2:
                print(f"[err] {url}: {e2}")
                return None, None, 0.0
        if e.code != 404:
            print(f"[http {e.code}] {url}")
        return None, e.code, 0.0
    except Exception as e:
        print(f"[err] {url}: {e}")
        return None, None, 0.0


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
        "entryCost": 3.3,
        "entryCurr": "div",
        "entries": {},
        "prices": {},
        "variantPrices": {},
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
    if isinstance(payload, dict) and isinstance(payload.get("lines"), list):
        return [r for r in payload["lines"] if isinstance(r, dict)]
    return []


def row_to_div_and_chaos(row: dict, core_primary: str, div_rate: float) -> tuple[float, float] | None:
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


def build_div_per_currency(
    div_rate: float,
    core_primary: str,
    core_rates: dict[str, float],
    exchange_by_id: dict[str, tuple[dict, str]],
) -> dict[str, float]:
    """Build mapping: trade2 currency slug -> value in Divine Orbs."""
    div_per: dict[str, float] = {
        "divine": 1.0,
        "chaos": 1.0 / div_rate,
    }

    for k, units_per_primary in core_rates.items():
        if units_per_primary <= 0:
            continue
        nk = norm(k)
        if core_primary in ("divine", "divine-orb"):
            div_per[nk] = 1.0 / units_per_primary
        elif core_primary in ("chaos", "chaos-orb"):
            div_per[nk] = (1.0 / units_per_primary) / div_rate

    for rid, (row, primary) in exchange_by_id.items():
        pair = row_to_div_and_chaos(row, primary, div_rate)
        if pair and pair[0] > 0:
            div_per.setdefault(rid, pair[0])

    resolved: dict[str, float] = dict(div_per)
    for trade_slug, aliases in TRADE_CURRENCY_ALIASES.items():
        if trade_slug in resolved and resolved[trade_slug] > 0:
            continue
        for alias in aliases:
            na = norm(alias)
            if na in div_per and div_per[na] > 0:
                resolved[trade_slug] = div_per[na]
                break

    return resolved


def build_trade2_query(spec: dict, status_option: str = "securable") -> dict:
    misc_filters: dict = {}
    if spec.get("identified") is False:
        misc_filters["identified"] = {"option": "false"}
    elif spec.get("identified") is True:
        misc_filters["identified"] = {"option": "true"}

    if spec.get("corrupted") is False:
        misc_filters["corrupted"] = {"option": "false"}
    elif spec.get("corrupted") is True:
        misc_filters["corrupted"] = {"option": "true"}

    filters: dict = {
        "trade_filters": {
            "filters": {
                "sale_type": {"option": "priced"},
            }
        },
    }
    if misc_filters:
        filters["misc_filters"] = {"filters": misc_filters}

    if spec.get("ilvl_min"):
        filters["type_filters"] = {
            "filters": {
                "ilvl": {"min": int(spec["ilvl_min"])},
            }
        }

    stats_filters = list(spec.get("stats_filters") or [])
    query_body: dict = {
        "status": {"option": status_option},
        "stats": [{"type": "and", "filters": stats_filters}],
        "filters": filters,
    }
    if spec.get("name"):
        query_body["name"] = spec["name"]
    if spec.get("type"):
        query_body["type"] = spec["type"]

    return {
        "query": query_body,
        "sort": {"price": "asc"},
    }


def compute_robust_div_price(listings: list[dict], div_per_currency: dict[str, float]) -> tuple[float | None, int]:
    """Convert listings to Divine Orbs, deduplicate by seller, trim lowest outliers, take median."""
    seen_sellers: set[str] = set()
    div_values: list[float] = []

    for entry in listings:
        if not isinstance(entry, dict):
            continue
        listing = entry.get("listing")
        if not isinstance(listing, dict):
            continue
        price = listing.get("price")
        if not isinstance(price, dict):
            continue

        amount = price.get("amount")
        curr = norm(price.get("currency") or "")
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            continue

        rate_div = div_per_currency.get(curr)
        if not rate_div or rate_div <= 0:
            continue

        account = listing.get("account")
        seller = str(account.get("name") or "").strip().lower() if isinstance(account, dict) else ""
        if seller:
            if seller in seen_sellers:
                continue
            seen_sellers.add(seller)

        div_values.append(float(amount) * rate_div)

    if not div_values:
        return None, 0

    div_values.sort()
    n = len(div_values)
    # Trim the cheapest 1-2 listings to avoid sniped / price-fixed outliers
    if n >= 6:
        sample = div_values[2:7]
    elif n >= 4:
        sample = div_values[1:min(n, 6)]
    else:
        sample = div_values

    return float(statistics.median(sample)), n


def query_trade2_once(
    league: str,
    spec: dict,
    div_rate: float,
    div_per_currency: dict[str, float],
    mode: str,
) -> tuple[dict | None, str, bool]:
    q_league = urllib.parse.quote(league, safe="")
    search_url = f"{TRADE2_BASE_URL}/api/trade2/search/poe2/{q_league}"

    for status_opt in ("securable", "online"):
        payload = build_trade2_query(spec, status_option=status_opt)
        search_res, status_code, rl_wait = fetch_json(search_url, data=payload, is_trade2=True)
        time.sleep(max(TRADE2_DELAY_SEC, rl_wait))

        if status_code == 403:
            return None, "trade2:blocked_403", True
        if not isinstance(search_res, dict):
            continue

        query_id = search_res.get("id")
        result_ids = search_res.get("result")
        if not query_id or not isinstance(result_ids, list) or not result_ids:
            continue

        batch = [str(x) for x in result_ids[:10] if x]
        if not batch:
            continue

        fetch_url = (
            f"{TRADE2_BASE_URL}/api/trade2/fetch/{','.join(batch)}"
            f"?query={urllib.parse.quote(str(query_id), safe='')}&realm=poe2"
        )
        fetch_res, fetch_code, rl_wait2 = fetch_json(fetch_url, is_trade2=True)
        time.sleep(max(TRADE2_DELAY_SEC, rl_wait2))

        if fetch_code == 403:
            return None, "trade2:blocked_403", True
        if not isinstance(fetch_res, dict) or not isinstance(fetch_res.get("result"), list):
            continue

        div_val, used_n = compute_robust_div_price(fetch_res["result"], div_per_currency)
        if div_val is not None and div_val > 0:
            chaos_val = div_val * div_rate
            tag = f"trade2:{mode}:{status_opt}:n={used_n}"
            return format_price(div_val, chaos_val), tag, False

    return None, "", False


def fetch_trade2_item_price(
    league: str,
    spec: dict,
    div_rate: float,
    div_per_currency: dict[str, float],
    default_mode: str = "clean",
) -> tuple[dict | None, str, bool]:
    """
    Fetch unique item or variant price via official PoE 2 Trade API.
    If 0 Unid listings exist and fallback_clean=True, retries with clean uncorrupted listings.
    """
    mode = "unid" if spec.get("identified") is False else default_mode
    fmt, tag, blocked = query_trade2_once(league, spec, div_rate, div_per_currency, mode=mode)
    if blocked or fmt:
        return fmt, tag, blocked

    if spec.get("identified") is False and spec.get("fallback_clean"):
        clean_spec = {
            **spec,
            "identified": None,
            "corrupted": False,
        }
        return query_trade2_once(league, clean_spec, div_rate, div_per_currency, mode="clean_fallback")

    return None, "", False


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
        if n in alias_norms or any(n.startswith(a + "-") for a in alias_norms):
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


def find_price(
    aliases: list[str],
    exchange_entries: list[tuple[dict, str, dict[str, str]]],
    stash_entries: list[tuple[dict, str]],
    div_rate: float,
) -> tuple[dict | None, str]:
    alias_norms = {norm(a) for a in aliases}

    for row, primary, id_to_name in exchange_entries:
        if match_target(row, alias_norms, id_to_name):
            pair = row_to_div_and_chaos(row, primary, div_rate)
            if pair:
                return format_price(pair[0], pair[1]), f"exchange:{row.get('id')}"

    matched_stash = [
        (row, primary)
        for row, primary in stash_entries
        if match_target(row, alias_norms, {})
    ]
    if matched_stash:
        matched_stash.sort(key=stash_sort_key)
        best_row, best_primary = matched_stash[0]
        pair = row_to_div_and_chaos(best_row, best_primary, div_rate)
        if pair:
            return format_price(pair[0], pair[1]), f"stash:{best_row.get('detailsId') or best_row.get('name')}"

    return None, ""


def main() -> None:
    prev = load_existing()
    prev_div = pick_number(prev, ("divRate",))

    matched_league: str | None = None
    exchange_entries: list[tuple[dict, str, dict[str, str]]] = []
    stash_entries: list[tuple[dict, str]] = []
    core_primary = "divine"
    core_rates: dict[str, float] = {}
    exchange_by_id: dict[str, tuple[dict, str]] = {}

    for league in LEAGUE_CANDIDATES:
        q_league = urllib.parse.quote_plus(league)
        got_any = False

        for entity_type in EXCHANGE_TYPES:
            url = (
                "https://poe.ninja/poe2/api/economy/exchange/current/overview"
                f"?league={q_league}&type={entity_type}"
            )
            data, _, _ = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
            if entity_type == "Currency" and primary:
                core_primary = primary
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
            data, _, _ = fetch_json(url)
            lines = extract_lines(data)
            if not lines:
                continue

            got_any = True
            primary, rates = extract_core(data)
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
    elif prev_div and prev_div > 1.0:
        div_rate = round(prev_div, 2)
        print("WARNING: live divRate not found, keeping previous value")
    else:
        print("ERROR: no live or previous divRate available; skipping write")
        sys.exit(1)

    active_league = matched_league or LEAGUE_CANDIDATES[0]
    div_per_currency = build_div_per_currency(div_rate, core_primary, core_rates, exchange_by_id)

    prev_entries = prev.get("entries") if isinstance(prev.get("entries"), dict) else {}
    entries: dict[str, dict[str, dict]] = {}
    matched_entries = 0
    total_entries = 0

    for boss_id, frag_map in ENTRY_TARGETS.items():
        entries[boss_id] = {}
        prev_boss_entries = prev_entries.get(boss_id) if isinstance(prev_entries.get(boss_id), dict) else {}
        for frag_id, aliases in frag_map.items():
            total_entries += 1
            fmt, tag = find_price(aliases, exchange_entries, stash_entries, div_rate)
            if fmt:
                entries[boss_id][frag_id] = fmt
                matched_entries += 1
                print(f"[entry:{boss_id}:{frag_id}] {fmt['price']} {fmt['curr']} ({tag})")
            elif isinstance(prev_boss_entries.get(frag_id), dict) and "price" in prev_boss_entries[frag_id]:
                entries[boss_id][frag_id] = prev_boss_entries[frag_id]

    tang_entry = entries.get("tangmazu", {}).get("ef_tang_1")
    entry_cost = tang_entry["price"] if tang_entry else prev.get("entryCost", 3.3)
    entry_curr = tang_entry["curr"] if tang_entry else prev.get("entryCurr", "div")

    prev_prices = prev.get("prices") if isinstance(prev.get("prices"), dict) else {}
    prev_sources = prev.get("priceSources") if isinstance(prev.get("priceSources"), dict) else {}
    prev_variant_prices = prev.get("variantPrices") if isinstance(prev.get("variantPrices"), dict) else {}
    prev_variant_sources = prev.get("variantPriceSources") if isinstance(prev.get("variantPriceSources"), dict) else {}

    prices: dict[str, dict] = {}
    price_sources: dict[str, str] = {}
    variant_prices: dict[str, dict] = {}
    variant_sources: dict[str, str] = {}

    # 1) Fetch all 12 boss uniques directly via official PoE 2 Trade API (Unidentified)
    trade2_blocked = False
    trade2_matched = 0
    trade2_unid_matched = 0
    if ENABLE_TRADE2:
        for item_key, spec in TRADE2_ITEM_TARGETS.items():
            if trade2_blocked:
                break
            fmt, tag, blocked = fetch_trade2_item_price(
                active_league, spec, div_rate, div_per_currency
            )
            if blocked:
                trade2_blocked = True
                print("WARNING: Trade2 API returned 403 (Cloudflare/WAF); skipping remaining Trade2 queries")
                break
            if fmt:
                prices[item_key] = fmt
                price_sources[item_key] = tag
                trade2_matched += 1
                if tag.startswith("trade2:unid:"):
                    trade2_unid_matched += 1
                print(f"[{item_key}] {fmt['price']} {fmt['curr']} ({tag})")
            else:
                print(f"[{item_key}] Trade2 lookup returned no price; falling back")

    # 2) Fetch informational variant prices (Split Personality classes + Raven-Touched gloves/staff)
    variant_matched = 0
    if ENABLE_TRADE2 and not trade2_blocked:
        for var_key, spec in TRADE2_VARIANT_TARGETS.items():
            if trade2_blocked:
                break
            fmt, tag, blocked = fetch_trade2_item_price(
                active_league, spec, div_rate, div_per_currency, default_mode="variant"
            )
            if blocked:
                trade2_blocked = True
                print("WARNING: Trade2 API returned 403 during variant lookups; skipping remaining variants")
                break
            if fmt:
                variant_prices[var_key] = fmt
                variant_sources[var_key] = tag
                variant_matched += 1
                print(f"[var:{var_key}] {fmt['price']} {fmt['curr']} ({tag})")
            else:
                print(f"[var:{var_key}] Trade2 lookup returned no price")

    # Preserve cached variant prices for any variant missed in this run
    for vk, vv in prev_variant_prices.items():
        if vk not in variant_prices and isinstance(vv, dict) and "price" in vv and "curr" in vv:
            variant_prices[vk] = vv
            if vk in prev_variant_sources:
                variant_sources[vk] = f"cached:{prev_variant_sources[vk]}"

    # 3) Fetch Exchange items + fallback for any unique that Trade2 didn't return
    for item_key, aliases in ITEM_TARGETS.items():
        if item_key in prices:
            continue

        # Never overwrite previously cached strict-Unid prices with identified poe.ninja stash prices
        spec = TRADE2_ITEM_TARGETS.get(item_key)
        if spec and spec.get("identified") is False and not spec.get("fallback_clean"):
            prev_row = prev_prices.get(item_key)
            prev_src = str(prev_sources.get(item_key) or "")
            if (
                isinstance(prev_row, dict)
                and "price" in prev_row
                and "curr" in prev_row
                and ("trade2:unid" in prev_src)
            ):
                prices[item_key] = prev_row
                price_sources[item_key] = f"cached:{prev_src}"
                print(f"[{item_key}] keeping cached Unid price {prev_row['price']} {prev_row['curr']} ({prev_src})")
                continue

        fmt, tag = find_price(aliases, exchange_entries, stash_entries, div_rate)
        if fmt:
            prices[item_key] = fmt
            price_sources[item_key] = tag
            print(f"[{item_key}] {fmt['price']} {fmt['curr']} ({tag})")

    # Preserve any missing prices from previous run
    for k, v in prev_prices.items():
        if k not in prices and isinstance(v, dict) and "price" in v and "curr" in v:
            prices[k] = v
            if k in prev_sources:
                price_sources[k] = f"cached:{prev_sources[k]}"

    payload = {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "league": active_league,
        "divRate": div_rate,
        "entryCost": entry_cost,
        "entryCurr": entry_curr,
        "entries": entries,
        "prices": prices,
        "priceSources": price_sources,
        "variantPrices": variant_prices,
        "variantPriceSources": variant_sources,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"DONE league={payload['league']} divRate={div_rate} "
        f"entries={matched_entries}/{total_entries} "
        f"trade2={trade2_matched}/{len(TRADE2_ITEM_TARGETS)} "
        f"(unid={trade2_unid_matched}/{len(TRADE2_ITEM_TARGETS)}) "
        f"variants={variant_matched}/{len(TRADE2_VARIANT_TARGETS)} "
        f"matched_items={len(prices)}/{len(ITEM_TARGETS)}"
    )


if __name__ == "__main__":
    main()
