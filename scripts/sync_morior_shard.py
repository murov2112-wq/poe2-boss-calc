from __future__ import annotations

import argparse
import itertools
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import update_prices as up

DEFAULT_TOP_N = 30

# Exact current Morior Invictus per-Socket-filled mod definitions (PoE 2)
MORIOR_EXACT_MOD_SPECS: dict[str, dict] = {
    "global_def": {
        "exact_tpls": (
            "#% increased global armour, evasion and energy shield per socket filled",
            "#% increased global defences per socket filled",
        ),
        "mode": "percent",
    },
    "all_res": {
        "exact_tpls": (
            "#% to all elemental resistances per socket filled",
            "#% to all elemental resistance per socket filled",
        ),
        "mode": "percent",
    },
    "life": {
        "exact_tpls": (
            "# to maximum life per socket filled",
        ),
        "mode": "flat",
    },
    "mana": {
        "exact_tpls": (
            "# to maximum mana per socket filled",
        ),
        "mode": "flat",
    },
    "chaos_res": {
        "exact_tpls": (
            "#% to chaos resistance per socket filled",
        ),
        "mode": "percent",
    },
    "all_attr": {
        "exact_tpls": (
            "# to all attributes per socket filled",
        ),
        "mode": "flat",
    },
    "stun": {
        "exact_tpls": (
            "# to stun threshold per socket filled",
        ),
        "mode": "flat",
    },
    "life_regen": {
        "exact_tpls": (
            "# life regeneration per second per socket filled",
            "regenerate # life per second per socket filled",
        ),
        "mode": "flat",
    },
    "crit_red": {
        "exact_tpls": (
            "hits against you have #% reduced critical damage bonus per socket filled",
            "hits against you have #% reduced extra damage from critical hits per socket filled",
        ),
        "mode": "percent",
    },
    "spirit": {
        "exact_tpls": (
            "# to spirit per socket filled",
        ),
        "mode": "flat",
    },
}

MORIOR_ALL_KEYS: tuple[str, ...] = tuple(m["key"] for m in up.MORIOR_ALL_MODS)
MORIOR_MOD_LABELS: dict[str, str] = {m["key"]: m["label"] for m in up.MORIOR_ALL_MODS}
MORIOR_MOD_TIER_WEIGHT: dict[str, int] = {
    "spirit": 100,
    "global_def": 95,
    "all_res": 75,
    "all_attr": 70,
    "chaos_res": 60,
    "life": 50,
    "mana": 45,
    "crit_red": 20,
    "life_regen": 15,
    "stun": 10,
}


def build_all_120_combos() -> list[dict]:
    """Generate all C(10, 3) = 120 unique 3-mod Morior Invictus combinations."""
    combos: list[dict] = []
    for trio in itertools.combinations(MORIOR_ALL_KEYS, 3):
        cid = "mor_" + "_".join(trio)
        lbl = " + ".join(MORIOR_MOD_LABELS[k] for k in trio)
        combos.append({
            "id": cid,
            "label": lbl,
            "mods": list(trio),
        })
    return combos


MORIOR_ALL_120_COMBOS: list[dict] = build_all_120_combos()
MORIOR_COMBO_BY_ID: dict[str, dict] = {c["id"]: c for c in MORIOR_ALL_120_COMBOS}
MORIOR_ORDER_120: dict[str, int] = {c["id"]: i for i, c in enumerate(MORIOR_ALL_120_COMBOS)}


def canonical_mod_tpl(text: str) -> str:
    """Normalize a PoE 2 stat string into a canonical template for exact matching."""
    s = str(text or "").strip().lower()
    s = re.sub(r"\(\s*\d+(?:\.\d+)?\s*-\s*\d+(?:\.\d+)?\s*\)", "#", s)
    s = re.sub(r"[+-]?\d+(?:\.\d+)?", "#", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"^\+\s*#", "#", s)
    return s.strip()


def classify_morior_mod_strict(text: str) -> str | None:
    """Strictly classify Morior Invictus mods, rejecting legacy % mods for flat stats."""
    tl = str(text or "").lower().strip()
    if not tl:
        return None
    tpl = canonical_mod_tpl(tl)
    for key, cfg in MORIOR_EXACT_MOD_SPECS.items():
        if tpl in cfg["exact_tpls"]:
            return key

    has_pct = "%" in tl
    has_inc = "increased" in tl or "more" in tl

    if (
        "global armour, evasion and energy shield" in tl
        or ("armour" in tl and "evasion" in tl and "energy shield" in tl)
        or "global defences" in tl
    ):
        return "global_def" if has_pct else None

    if "all elemental resistance" in tl or "all elemental resistances" in tl:
        return "all_res" if has_pct else None

    if "chaos resistance" in tl and not any(b in tl for b in ("penetration", "damage", "maximum chaos")):
        return "chaos_res" if has_pct else None

    if "critical" in tl and ("damage bonus" in tl or "extra damage" in tl) and ("reduced" in tl or "less" in tl):
        return "crit_red" if has_pct else None

    if "life regeneration" in tl or ("regenerate" in tl and "life" in tl):
        return "life_regen" if (not has_pct and not has_inc) else None

    if "maximum life" in tl and not any(b in tl for b in ("regen", "leech", "recoup", "flask", "minion", "cost")):
        return "life" if (not has_pct and not has_inc) else None

    if "maximum mana" in tl and not any(b in tl for b in ("regen", "leech", "recoup", "flask", "cost")):
        return "mana" if (not has_pct and not has_inc) else None

    if "all attributes" in tl and not any(b in tl for b in ("requirement", "damage", "minion")):
        return "all_attr" if (not has_pct and not has_inc) else None

    if "stun threshold" in tl:
        return "stun" if (not has_pct and not has_inc) else None

    if "spirit" in tl and not any(b in tl for b in ("reservation", "efficiency", "minion", "cost")):
        return "spirit" if (not has_pct and not has_inc) else None

    return None


def resolve_morior_stats_exact(
    stats_payload: dict | list | None,
    sample_mods: list[str],
) -> dict[str, dict]:
    """Resolve all 10 current Morior Invictus stat IDs with exact flat/percent enforcement."""
    if not isinstance(stats_payload, dict) or not isinstance(stats_payload.get("result"), list):
        return {}

    all_explicit: list[dict] = []
    for grp in stats_payload["result"]:
        if not isinstance(grp, dict) or not isinstance(grp.get("entries"), list):
            continue
        gid = str(grp.get("id") or "").lower()
        for e in grp["entries"]:
            if isinstance(e, dict) and (
                str(e.get("id") or "").startswith("explicit.") or gid == "explicit"
            ):
                all_explicit.append(e)

    sample_tpls = {canonical_mod_tpl(m) for m in (sample_mods or []) if m}
    socket_markers = (
        "per socket filled",
        "per filled socket",
        "per socketed",
        "for each socketed",
        "per rune or soul core",
        "per soul core or rune",
    )
    banned_words = (
        "gem", "skill", "abyss", "jewel",
        "red socket", "green socket", "blue socket", "white socket",
    )

    cands: dict[str, list[tuple[int, str, str]]] = {k: [] for k in MORIOR_ALL_KEYS}

    for e in all_explicit:
        eid = str(e.get("id") or "")
        txt = str(e.get("text") or "").strip()
        if not eid or not txt or "|" in eid:
            continue
        tl = txt.lower()
        if not any(mk in tl for mk in socket_markers):
            continue
        if any(b in tl for b in banned_words):
            continue

        key = classify_morior_mod_strict(txt)
        if not key or key not in cands:
            continue

        tpl = canonical_mod_tpl(txt)
        cfg = MORIOR_EXACT_MOD_SPECS[key]
        score = 0
        if tpl in cfg["exact_tpls"]:
            score += 1000
        if "per socket filled" in tl:
            score += 250
        elif "per filled socket" in tl:
            score += 180
        else:
            score += 40
        if tpl in sample_tpls:
            score += 200
        if "#" in txt:
            score += 10
        if key == "global_def" and "global armour, evasion and energy shield" in tl:
            score += 80

        cands[key].append((score, eid, txt))

    out: dict[str, dict] = {}
    for k in MORIOR_ALL_KEYS:
        if cands[k]:
            cands[k].sort(key=lambda x: (-x[0], len(x[2])))
            _, bid, btxt = cands[k][0]
            out[k] = {"statId": bid, "modText": btxt}
            print(f"[morior:mod:{k}] {bid} -> {btxt!r}")
        else:
            out[k] = {"statId": "", "modText": ""}
            print(f"[morior:mod:{k}] MISSING")
    return out


def get_active_top_combos(prev: dict) -> list[dict]:
    """Load dynamic Top-N combo definitions from data/prices.json, falling back to default 25."""
    prev_morior = prev.get("morior") if isinstance(prev.get("morior"), dict) else {}
    raw_ids = prev_morior.get("topIds")
    if isinstance(raw_ids, list) and raw_ids:
        seen: set[str] = set()
        out: list[dict] = []
        for cid in raw_ids:
            if isinstance(cid, str) and cid in MORIOR_COMBO_BY_ID and cid not in seen:
                seen.add(cid)
                out.append(MORIOR_COMBO_BY_ID[cid])
        if out:
            return out
    return [MORIOR_COMBO_BY_ID[c["id"]] for c in up.MORIOR_OPTIMAL_COMBOS if c["id"] in MORIOR_COMBO_BY_ID]


def cell_to_div(cell: dict | None, div_rate: float) -> float:
    if not isinstance(cell, dict):
        return -1.0
    p = cell.get("price")
    if not isinstance(p, (int, float)) or isinstance(p, bool) or p < 0:
        return -1.0
    curr = str(cell.get("curr") or "div").lower()
    if curr == "chaos":
        return float(p) / max(1.0, float(div_rate))
    return float(p)


def combo_tie_weight(mods: list[str]) -> int:
    return sum(MORIOR_MOD_TIER_WEIGHT.get(m, 0) for m in (mods or []))


def _init_morior_trade_context(active_league: str, shard_name: str) -> tuple[str, str, dict, dict[str, dict]] | None:
    catalog = up.fetch_trade2_item_catalog()
    base = up.resolve_spec_with_catalog(
        {"name": "Morior Invictus", "type": "Grand Regalia"}, catalog
    )
    item_name = base.get("name") or "Morior Invictus"
    item_type = base.get("type") or "Grand Regalia"
    socket_filter = up.resolve_trade2_socket_filter()

    stats_res, stats_code, _ = up.fetch_json(
        f"{up.TRADE2_BASE_URL}/api/trade2/data/stats", is_trade2=True
    )
    if stats_code != 200 or not stats_res:
        print(f"WARNING: Morior stats fetch failed on {shard_name} (code={stats_code})")
        return None

    sample_mods = up.sample_morior_explicit_mods(active_league, item_name, item_type)
    resolved_mods = resolve_morior_stats_exact(stats_res, sample_mods)
    return item_name, item_type, socket_filter, resolved_mods


def _fetch_floor_cells(
    active_league: str,
    item_name: str,
    item_type: str,
    socket_filter: dict,
    div_rate: float,
    div_per_currency: dict[str, float],
    shard_name: str,
) -> tuple[dict[str, dict], bool]:
    floor_out: dict[str, dict] = {}
    blocked_all = False
    for bkey, is_corr, s_min, s_max in (("u4", False, 4, 4), ("c4", True, 4, 4)):
        f_url = up.build_trade2_web_url(
            active_league,
            name=item_name,
            item_type=item_type,
            identified=True,
            corrupted=is_corr,
            sockets_min=s_min,
            sockets_max=s_max,
            socket_filter=socket_filter,
        )
        fcell: dict = {"url": f_url}
        if not blocked_all:
            spec = {
                "name": item_name,
                "type": item_type,
                "identified": True,
                "corrupted": is_corr,
                "sockets_min": s_min,
                "sockets_max": s_max,
                "socket_filter": socket_filter,
                "stats_filters": [],
            }
            fmt, tag, blocked, _ = up.query_trade2_once(
                active_league,
                spec,
                div_rate,
                div_per_currency,
                mode=f"mor_floor_{bkey}",
                allow_online_fallback=False,
            )
            if blocked:
                blocked_all = True
                print(f"WARNING: Trade2 API returned 403 on {shard_name} (floor)")
            elif fmt:
                fcell["price"] = fmt["price"]
                fcell["curr"] = fmt["curr"]
                fcell["src"] = tag
                print(f"[morior:floor:{bkey}] {fmt['price']} {fmt['curr']} ({tag})")
            else:
                print(f"[morior:floor:{bkey}] empty (securable)")
        floor_out[bkey] = fcell
    return floor_out, blocked_all


def run_morior_shard_work(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    combos_pool: list[dict],
    buckets: tuple[tuple[str, bool, int, int | None], ...],
    shard_index: int,
    shard_count: int,
    mode_label: str,
) -> dict:
    """Generic fast sharded Morior worker (securable-only, no online fallback)."""
    shard_name = f"{mode_label}_{shard_index + 1}"
    empty_ret = {
        "shard": shard_name,
        "mode": mode_label,
        "divRate": div_rate,
        "morior": {},
        "variant_matched": 0,
        "variant_total": 0,
    }
    if not up.ENABLE_TRADE2:
        return empty_ret

    ctx = _init_morior_trade_context(active_league, shard_name)
    if ctx is None:
        return empty_ret
    item_name, item_type, socket_filter, resolved_mods = ctx

    my_combos = [
        c for i, c in enumerate(combos_pool)
        if i % shard_count == shard_index
    ]

    blocked_all = False
    floor_out: dict[str, dict] = {}
    if shard_index == shard_count - 1:
        floor_out, blocked_all = _fetch_floor_cells(
            active_league, item_name, item_type, socket_filter,
            div_rate, div_per_currency, shard_name,
        )

    matched_cells = 0
    total_cells = len(my_combos) * len(buckets)
    combos_out: list[dict] = []

    for cdef in my_combos:
        stat_ids = [resolved_mods.get(m, {}).get("statId", "") for m in cdef["mods"]]
        if not all(stat_ids):
            print(f"[morior:{cdef['id']}] skipped — unresolved stat IDs: {stat_ids}")
            continue
        stats_filters = [{"id": sid} for sid in stat_ids]
        row: dict = {
            "id": cdef["id"],
            "label": cdef["label"],
            "mods": list(cdef["mods"]),
        }

        for bkey, is_corr, s_min, s_max in buckets:
            b_url = up.build_trade2_web_url(
                active_league,
                name=item_name,
                item_type=item_type,
                corrupted=is_corr,
                stats_filters=stats_filters,
                sockets_min=s_min,
                sockets_max=s_max,
                socket_filter=socket_filter,
            )
            cell: dict = {"url": b_url}
            if not blocked_all:
                spec = {
                    "name": item_name,
                    "type": item_type,
                    "identified": None,
                    "corrupted": is_corr,
                    "sockets_min": s_min,
                    "sockets_max": s_max,
                    "socket_filter": socket_filter,
                    "stats_filters": stats_filters,
                }
                fmt, tag, blocked, _ = up.query_trade2_once(
                    active_league,
                    spec,
                    div_rate,
                    div_per_currency,
                    mode=f"mor_{bkey}",
                    allow_online_fallback=False,
                )
                if blocked:
                    blocked_all = True
                    print(
                        f"WARNING: Trade2 API returned 403 on {shard_name}; "
                        "stopping remaining Morior queries"
                    )
                elif fmt:
                    cell["price"] = fmt["price"]
                    cell["curr"] = fmt["curr"]
                    cell["src"] = tag
                    matched_cells += 1
                    print(f"[morior:{cdef['id']}:{bkey}] {fmt['price']} {fmt['curr']} ({tag})")
                else:
                    print(f"[morior:{cdef['id']}:{bkey}] empty (securable)")
            row[bkey] = cell
        combos_out.append(row)

    return {
        "shard": shard_name,
        "mode": mode_label,
        "divRate": div_rate,
        "morior": {
            "league": active_league,
            "itemName": item_name,
            "itemType": item_type,
            "socketFilter": socket_filter,
            "mods": resolved_mods,
            "floor": floor_out,
            "combos": combos_out,
        },
        "variant_matched": matched_cells,
        "variant_total": total_cells,
    }


def _merge_cell(prev_cell: dict | None, new_cell: dict | None) -> dict:
    out = dict(prev_cell) if isinstance(prev_cell, dict) else {}
    if not isinstance(new_cell, dict):
        return out
    if isinstance(new_cell.get("url"), str) and new_cell["url"]:
        out["url"] = new_cell["url"]
    if "price" in new_cell and "curr" in new_cell:
        out["price"] = new_cell["price"]
        out["curr"] = new_cell["curr"]
        if "src" in new_cell:
            out["src"] = new_cell["src"]
    elif "price" in out and isinstance(out.get("src"), str) and not out["src"].startswith("cached:"):
        out["src"] = f"cached:{out['src']}"
    return out


def _collect_partials(paths: list[Path]) -> tuple[list[dict], int, int, float | None]:
    partial_moriors: list[dict] = []
    matched_cells = 0
    total_cells = 0
    latest_div_rate: float | None = None

    for p in paths:
        files = sorted(p.glob("*.json")) if p.is_dir() else ([p] if p.exists() else [])
        for fp in files:
            part = json.loads(fp.read_text(encoding="utf-8"))
            if not isinstance(part, dict):
                continue
            dr = part.get("divRate")
            if isinstance(dr, (int, float)) and not isinstance(dr, bool) and dr > 1.0:
                latest_div_rate = float(dr)
            pm = part.get("morior")
            if isinstance(pm, dict) and (pm.get("combos") or pm.get("mods") or pm.get("floor")):
                partial_moriors.append(pm)
            matched_cells += int(part.get("variant_matched") or 0)
            total_cells += int(part.get("variant_total") or 0)

    return partial_moriors, matched_cells, total_cells, latest_div_rate


def _merge_header_and_mods(prev_morior: dict, partial_moriors: list[dict]) -> tuple[dict, set[str]]:
    prev_mods = prev_morior.get("mods") if isinstance(prev_morior.get("mods"), dict) else {}
    merged: dict = {
        "updatedAt": prev_morior.get("updatedAt"),
        "scanUpdatedAt": prev_morior.get("scanUpdatedAt"),
        "scanTotal": prev_morior.get("scanTotal"),
        "topN": prev_morior.get("topN"),
        "topIds": list(prev_morior.get("topIds") or []) if isinstance(prev_morior.get("topIds"), list) else [],
        "league": prev_morior.get("league") or "",
        "itemName": prev_morior.get("itemName") or "Morior Invictus",
        "itemType": prev_morior.get("itemType") or "Grand Regalia",
        "socketFilter": (
            dict(prev_morior["socketFilter"])
            if isinstance(prev_morior.get("socketFilter"), dict)
            else dict(up.MORIOR_DEFAULT_SOCKET_FILTER)
        ),
        "mods": dict(prev_mods),
        "floor": dict(prev_morior.get("floor") or {}),
    }

    for pm in partial_moriors:
        if pm.get("league"):
            merged["league"] = pm["league"]
        if pm.get("itemName"):
            merged["itemName"] = pm["itemName"]
        if pm.get("itemType"):
            merged["itemType"] = pm["itemType"]
        if isinstance(pm.get("socketFilter"), dict) and pm["socketFilter"].get("id"):
            merged["socketFilter"] = dict(pm["socketFilter"])
        if isinstance(pm.get("mods"), dict):
            for mk, mv in pm["mods"].items():
                if isinstance(mv, dict) and mv.get("statId"):
                    merged["mods"][mk] = mv
                elif mk not in merged["mods"]:
                    merged["mods"][mk] = mv
        if isinstance(pm.get("floor"), dict):
            for fk, fv in pm["floor"].items():
                if isinstance(fv, dict):
                    merged["floor"][fk] = _merge_cell(merged["floor"].get(fk), fv)

    changed_mod_keys = {
        mk
        for mk, mv in merged["mods"].items()
        if isinstance(mv, dict)
        and mv.get("statId")
        and str((prev_mods.get(mk) or {}).get("statId") or "") not in ("", str(mv["statId"]))
    }
    return merged, changed_mod_keys


def _build_missing_bucket_urls(row: dict, merged: dict) -> None:
    """Ensure u4/c4/c5 all have valid Trade2 URLs even for newly discovered Top-30 combos."""
    mods_meta = merged.get("mods") or {}
    stat_ids = [str((mods_meta.get(mk) or {}).get("statId") or "") for mk in (row.get("mods") or [])]
    if not stat_ids or not all(stat_ids):
        return
    stats_filters = [{"id": sid} for sid in stat_ids]
    league = merged.get("league") or "Conquerors of Wraeclast"
    item_name = merged.get("itemName") or "Morior Invictus"
    item_type = merged.get("itemType") or "Grand Regalia"
    sf = merged.get("socketFilter") or up.MORIOR_DEFAULT_SOCKET_FILTER

    for bkey, is_corr, s_min, s_max in (("u4", False, 4, 4), ("c4", True, 4, 4), ("c5", True, 5, None)):
        cell = row.get(bkey)
        if not isinstance(cell, dict):
            cell = {}
            row[bkey] = cell
        if not cell.get("url"):
            cell["url"] = up.build_trade2_web_url(
                league,
                name=item_name,
                item_type=item_type,
                corrupted=is_corr,
                stats_filters=stats_filters,
                sockets_min=s_min,
                sockets_max=s_max,
                socket_filter=sf,
            )


def merge_morior_scan_120(paths: list[Path], top_n: int, t0: float) -> None:
    """Merge 120-combo u4 scan, auto-select Top-N most expensive combos, and update data/prices.json."""
    prev = up.load_existing()
    prev_morior = prev.get("morior") if isinstance(prev.get("morior"), dict) else {}
    partial_moriors, matched_cells, total_cells, shard_div_rate = _collect_partials(paths)

    if not partial_moriors:
        print("WARNING: No Morior 120-scan data collected; keeping existing data/prices.json")
        return

    div_rate = shard_div_rate or up.pick_number(prev, ("divRate",)) or 27.6
    merged, changed_mod_keys = _merge_header_and_mods(prev_morior, partial_moriors)

    prev_combos_by_id: dict[str, dict] = {}
    if isinstance(prev_morior.get("combos"), list):
        for c in prev_morior["combos"]:
            if not isinstance(c, dict):
                continue
            cid = c.get("id")
            if cid in MORIOR_COMBO_BY_ID:
                if changed_mod_keys and changed_mod_keys.intersection(c.get("mods") or []):
                    continue
                prev_combos_by_id[cid] = json.loads(json.dumps(c))

    scanned_by_id: dict[str, dict] = {}
    for pm in partial_moriors:
        for c in pm.get("combos") or []:
            if not isinstance(c, dict):
                continue
            cid = c.get("id")
            if cid not in MORIOR_COMBO_BY_ID:
                continue
            cdef = MORIOR_COMBO_BY_ID[cid]
            prev_row = prev_combos_by_id.get(cid) or {}
            row = {
                "id": cid,
                "label": cdef["label"],
                "mods": list(cdef["mods"]),
                "u4": _merge_cell(prev_row.get("u4"), c.get("u4")),
                "c4": dict(prev_row.get("c4")) if isinstance(prev_row.get("c4"), dict) else {},
                "c5": dict(prev_row.get("c5")) if isinstance(prev_row.get("c5"), dict) else {},
            }
            _build_missing_bucket_urls(row, merged)
            scanned_by_id[cid] = row

    # Rank all scanned combos by live 4s Uncorr price (Div) descending
    ranked = sorted(
        scanned_by_id.values(),
        key=lambda r: (
            cell_to_div(r.get("u4"), div_rate),
            cell_to_div(r.get("c5"), div_rate),
            combo_tie_weight(r.get("mods") or []),
            -MORIOR_ORDER_120.get(r["id"], 999),
        ),
        reverse=True,
    )

    priced_count = sum(1 for r in ranked if cell_to_div(r.get("u4"), div_rate) >= 0)
    if priced_count < 10:
        print(
            f"WARNING: Only {priced_count}/120 combos priced in scan (possible API block); "
            "keeping previous topIds if available"
        )
        if prev_morior.get("topIds"):
            return

    top_rows = ranked[:max(1, top_n)]
    top_ids = [r["id"] for r in top_rows]

    now_iso = datetime.now(timezone.utc).isoformat()
    merged["topIds"] = top_ids
    merged["topN"] = len(top_ids)
    merged["scanTotal"] = len(MORIOR_ALL_120_COMBOS)
    merged["scanUpdatedAt"] = now_iso
    if not merged.get("updatedAt"):
        merged["updatedAt"] = now_iso
    merged["combos"] = top_rows

    payload = dict(prev) if isinstance(prev, dict) else {}
    payload.setdefault("schemaVersion", up.SCHEMA_VERSION)
    payload["morior"] = merged

    up.OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    up.OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    elapsed = time.monotonic() - t0
    top5_preview = [
        f"{r['label']}={r['u4'].get('price', '?')}{r['u4'].get('curr', '')}"
        for r in top_rows[:5]
    ]
    print(
        f"SCAN-120 MERGE DONE in {elapsed:.1f}s "
        f"scanned={len(scanned_by_id)}/120 priced={priced_count} "
        f"selected_top={len(top_ids)} top5={top5_preview}"
    )


def merge_morior_partials(paths: list[Path], t0: float) -> None:
    """Merge 3-hour Top-N (u4/c4/c5) Morior shards into data/prices.json (all 120 IDs supported)."""
    prev = up.load_existing()
    prev_morior = prev.get("morior") if isinstance(prev.get("morior"), dict) else {}
    partial_moriors, matched_cells, total_cells, _ = _collect_partials(paths)

    if not partial_moriors:
        print("WARNING: No Morior shard data collected; keeping existing data/prices.json")
        return

    merged, changed_mod_keys = _merge_header_and_mods(prev_morior, partial_moriors)

    combos_by_id: dict[str, dict] = {}
    if isinstance(prev_morior.get("combos"), list):
        for c in prev_morior["combos"]:
            if not isinstance(c, dict):
                continue
            cid = c.get("id")
            if cid not in MORIOR_COMBO_BY_ID:
                continue
            if changed_mod_keys and changed_mod_keys.intersection(c.get("mods") or []):
                continue
            combos_by_id[cid] = json.loads(json.dumps(c))

    if changed_mod_keys:
        print(f"[morior:merge] statId changed for {sorted(changed_mod_keys)}; cleared stale cached combos")

    for pm in partial_moriors:
        for c in pm.get("combos") or []:
            if not isinstance(c, dict):
                continue
            cid = c.get("id")
            if cid not in MORIOR_COMBO_BY_ID:
                continue
            cdef = MORIOR_COMBO_BY_ID[cid]
            prev_row = combos_by_id.get(cid) or {}
            next_row = {
                "id": cid,
                "label": cdef["label"],
                "mods": list(cdef["mods"]),
            }
            for bkey in ("u4", "c4", "c5"):
                next_row[bkey] = _merge_cell(prev_row.get(bkey), c.get(bkey))
            _build_missing_bucket_urls(next_row, merged)
            combos_by_id[cid] = next_row

    # Keep active topIds order if available; otherwise keep all merged combos ordered cleanly
    active_ids = [cid for cid in (merged.get("topIds") or []) if cid in combos_by_id]
    if active_ids:
        merged["combos"] = [combos_by_id[cid] for cid in active_ids]
    else:
        merged["combos"] = [
            combos_by_id[cid]
            for cid in sorted(combos_by_id.keys(), key=lambda x: MORIOR_ORDER_120.get(x, 999))
        ]

    merged["updatedAt"] = datetime.now(timezone.utc).isoformat()
    payload = dict(prev) if isinstance(prev, dict) else {}
    payload.setdefault("schemaVersion", up.SCHEMA_VERSION)
    payload["morior"] = merged

    up.OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    up.OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    elapsed = time.monotonic() - t0
    print(
        f"MORIOR MERGE DONE in {elapsed:.1f}s "
        f"combos={len(merged['combos'])} cells={matched_cells}/{total_cells}"
    )


def wrap_main_merge_preserve_morior(paths: list[Path]) -> None:
    """Run update_prices.py --merge while preserving the dynamic 120/Top-30 morior block verbatim."""
    prev = up.load_existing()
    saved_morior = prev.get("morior") if isinstance(prev.get("morior"), dict) else None

    cmd = [sys.executable, str(SCRIPT_DIR / "update_prices.py"), "--merge", *[str(p) for p in paths]]
    res = subprocess.run(cmd)
    if res.returncode != 0:
        sys.exit(res.returncode)

    if saved_morior and (saved_morior.get("combos") or saved_morior.get("topIds") or saved_morior.get("mods")):
        updated = up.load_existing()
        updated["morior"] = saved_morior
        up.OUT_PATH.write_text(
            json.dumps(updated, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(
            f"[preserve-morior] restored dynamic morior block "
            f"(combos={len(saved_morior.get('combos') or [])}, topIds={len(saved_morior.get('topIds') or [])})"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Dynamic 120-scan & Top-30 Morior Invictus sync (securable-only, exact 10 mods)."
    )
    parser.add_argument("--scan-120", action="store_true", help="Scan all 120 combos (u4 only) for this shard.")
    parser.add_argument("--shard-index", type=int, help="0-based shard index.")
    parser.add_argument("--shard-count", type=int, default=10, help="Total number of shards.")
    parser.add_argument("--out", type=Path, help="Output JSON path for shard result.")
    parser.add_argument("--merge", nargs="+", type=Path, help="Merge Top-N (u4/c4/c5) Morior partials into data/prices.json.")
    parser.add_argument("--merge-scan", nargs="+", type=Path, help="Merge 120-combo u4 scan partials and pick Top-N.")
    parser.add_argument("--top-n", type=int, default=DEFAULT_TOP_N, help="Number of top combos to keep from 120-scan (default: 30).")
    parser.add_argument("--wrap-main-merge", nargs="+", type=Path, help="Run update_prices.py --merge while preserving dynamic morior block.")
    args = parser.parse_args()

    t0 = time.monotonic()

    if args.wrap_main_merge:
        wrap_main_merge_preserve_morior(args.wrap_main_merge)
        return

    if args.merge_scan:
        merge_morior_scan_120(args.merge_scan, top_n=args.top_n, t0=t0)
        return

    if args.merge:
        merge_morior_partials(args.merge, t0)
        return

    if args.shard_index is None:
        parser.error("Provide --shard-index, --merge, --merge-scan, or --wrap-main-merge")
    if args.shard_count < 1 or not (0 <= args.shard_index < args.shard_count):
        parser.error(f"--shard-index must be in 0..{args.shard_count - 1}")

    prev = up.load_existing()
    prev_div = up.pick_number(prev, ("divRate",))
    snap = up.fetch_poe_ninja_snapshot(prev_div, currency_only=True)

    if args.scan_120:
        combos_pool = MORIOR_ALL_120_COMBOS
        buckets = (("u4", False, 4, 4),)
        mode_label = "scan120"
    else:
        combos_pool = get_active_top_combos(prev)
        buckets = (
            ("u4", False, 4, 4),
            ("c4", True, 4, 4),
            ("c5", True, 5, None),
        )
        mode_label = "morior"

    part = run_morior_shard_work(
        snap["league"],
        snap["div_rate"],
        snap["div_per_currency"],
        combos_pool=combos_pool,
        buckets=buckets,
        shard_index=args.shard_index,
        shard_count=args.shard_count,
        mode_label=mode_label,
    )
    out_file = args.out or Path(f"partials/{mode_label}_{args.shard_index + 1}.json")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(part, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    elapsed = time.monotonic() - t0
    print(
        f"{mode_label.upper()} SHARD {args.shard_index + 1}/{args.shard_count} DONE in {elapsed:.1f}s "
        f"cells={part['variant_matched']}/{part['variant_total']} -> {out_file}"
    )


if __name__ == "__main__":
    main()
