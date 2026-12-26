from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import update_prices as up


def run_morior_fast_shard(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    shard_index: int,
    shard_count: int,
) -> dict:
    """Fetch a small slice of the 25 Morior combos with securable-only (no online fallback)."""
    shard_name = f"morior_{shard_index + 1}"
    empty_ret = {
        "shard": shard_name,
        "morior": {},
        "variant_matched": 0,
        "variant_total": 0,
    }
    if not up.ENABLE_TRADE2:
        return empty_ret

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
        return empty_ret

    sample_mods = up.sample_morior_explicit_mods(active_league, item_name, item_type)
    resolved_mods = up.resolve_morior_stats(stats_res, sample_mods)

    my_combos = [
        c
        for i, c in enumerate(up.MORIOR_OPTIMAL_COMBOS)
        if i % shard_count == shard_index
    ]

    buckets = (
        ("u4", False, 4, 4),
        ("c4", True, 4, 4),
        ("c5", True, 5, None),
    )

    blocked_all = False
    floor_out: dict[str, dict] = {}
    matched_cells = 0
    total_cells = len(my_combos) * len(buckets)

    # Run the 2 base floor checks on the last shard (which has 3 combos instead of 4)
    floor_shard_idx = shard_count - 1
    if shard_index == floor_shard_idx:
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


def merge_morior_partials(paths: list[Path], t0: float) -> None:
    prev = up.load_existing()
    prev_morior = prev.get("morior") if isinstance(prev.get("morior"), dict) else {}

    partial_moriors: list[dict] = []
    matched_cells = 0
    total_cells = 0

    for p in paths:
        files = sorted(p.glob("*.json")) if p.is_dir() else ([p] if p.exists() else [])
        for fp in files:
            part = json.loads(fp.read_text(encoding="utf-8"))
            if not isinstance(part, dict):
                continue
            pm = part.get("morior")
            if isinstance(pm, dict) and (pm.get("combos") or pm.get("mods") or pm.get("floor")):
                partial_moriors.append(pm)
            matched_cells += int(part.get("variant_matched") or 0)
            total_cells += int(part.get("variant_total") or 0)

    if not partial_moriors:
        print("WARNING: No Morior shard data collected; keeping existing data/prices.json")
        return

    morior_data = up.merge_morior_data(prev_morior, partial_moriors)
    payload = dict(prev) if isinstance(prev, dict) else {}
    payload.setdefault("schemaVersion", up.SCHEMA_VERSION)
    payload["morior"] = morior_data

    up.OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    up.OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    elapsed = time.monotonic() - t0
    print(
        f"MORIOR MERGE DONE in {elapsed:.1f}s "
        f"combos={len(morior_data.get('combos', []))}/{len(up.MORIOR_OPTIMAL_COMBOS)} "
        f"cells={matched_cells}/{total_cells}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fast sharded Morior Invictus price sync (securable-only, no online fallback)."
    )
    parser.add_argument("--shard-index", type=int, help="0-based shard index.")
    parser.add_argument("--shard-count", type=int, default=8, help="Total number of Morior shards (default: 8).")
    parser.add_argument("--out", type=Path, help="Output JSON path for shard result.")
    parser.add_argument("--merge", nargs="+", type=Path, help="Merge Morior partial JSONs into data/prices.json.")
    args = parser.parse_args()

    t0 = time.monotonic()

    if args.merge:
        merge_morior_partials(args.merge, t0)
        return

    if args.shard_index is None:
        parser.error("Provide either --shard-index or --merge")
    if args.shard_count < 1 or not (0 <= args.shard_index < args.shard_count):
        parser.error(f"--shard-index must be in 0..{args.shard_count - 1}")

    prev = up.load_existing()
    prev_div = up.pick_number(prev, ("divRate",))
    snap = up.fetch_poe_ninja_snapshot(prev_div, currency_only=True)

    part = run_morior_fast_shard(
        snap["league"],
        snap["div_rate"],
        snap["div_per_currency"],
        shard_index=args.shard_index,
        shard_count=args.shard_count,
    )
    out_file = args.out or Path(f"partials/morior_{args.shard_index + 1}.json")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(part, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    elapsed = time.monotonic() - t0
    print(
        f"MORIOR SHARD {args.shard_index + 1}/{args.shard_count} DONE in {elapsed:.1f}s "
        f"cells={part['variant_matched']}/{part['variant_total']} -> {out_file}"
    )


if __name__ == "__main__":
    main()
