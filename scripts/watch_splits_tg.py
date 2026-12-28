from __future__ import annotations

import argparse
import html as html_lib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import update_prices as up

SPLIT_TARGETS: tuple[dict, ...] = (
    {"key": "r6", "kind": "unid", "label": "Split Personality (Unid)"},
    {"key": "sp_sorceress", "kind": "variant", "label": "Sorceress Starting Point"},
    {"key": "sp_ranger", "kind": "variant", "label": "Ranger Starting Point"},
    {"key": "sp_templar", "kind": "variant", "label": "Templar Starting Point"},
    {"key": "sp_shadow", "kind": "variant", "label": "Shadow Starting Point"},
    {"key": "sp_warrior", "kind": "variant", "label": "Warrior Starting Point"},
    {"key": "sp_mercenary", "kind": "variant", "label": "Mercenary Starting Point"},
)

HISTORY_RETENTION_SEC = 24 * 3600


def env_float(name: str, default: float) -> float:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        val = float(raw.replace(",", "."))
        return val if val > 0 else default
    except ValueError:
        return default


def row_to_div(row: dict | None, div_rate: float) -> float | None:
    if not isinstance(row, dict):
        return None
    p = row.get("price")
    if not isinstance(p, (int, float)) or isinstance(p, bool) or p <= 0:
        return None
    curr = str(row.get("curr") or "div").strip().lower()
    if curr == "chaos":
        return round(float(p) / max(1.0, float(div_rate)), 2)
    return round(float(p), 2)


def fmt_div(val: float) -> str:
    if abs(val - round(val)) < 0.05:
        return f"{round(val):.0f}"
    return f"{val:.1f}"


def fmt_age_ru(delta_sec: float) -> str:
    mins = max(1, int(round(delta_sec / 60)))
    if mins < 60:
        return f"{mins}м"
    hours = mins // 60
    rem = mins % 60
    return f"{hours}ч {rem}м" if rem else f"{hours}ч"


def load_state(state_path: Path, prices_prev: dict, div_rate: float, now_ts: float) -> dict:
    if state_path.exists():
        try:
            data = json.loads(state_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("items"), dict):
                return data
        except Exception as exc:
            print(f"WARNING: Failed to read {state_path}: {exc}")

    # First run or cache miss: seed initial baseline from data/prices.json
    seeded_ts = now_ts - 600
    raw_upd = prices_prev.get("updatedAt")
    if isinstance(raw_upd, str) and raw_upd.strip():
        try:
            seeded_ts = datetime.fromisoformat(raw_upd.replace("Z", "+00:00")).timestamp()
        except Exception:
            pass

    items_state: dict[str, dict] = {}
    prev_prices = prices_prev.get("prices") if isinstance(prices_prev.get("prices"), dict) else {}
    prev_vars = prices_prev.get("variantPrices") if isinstance(prices_prev.get("variantPrices"), dict) else {}
    prev_rate = up.pick_number(prices_prev, ("divRate",)) or div_rate

    for tgt in SPLIT_TARGETS:
        k = tgt["key"]
        row = prev_prices.get(k) if tgt["kind"] == "unid" else prev_vars.get(k)
        p_div = row_to_div(row, prev_rate)
        hist = [{"ts": int(seeded_ts), "div": p_div}] if p_div is not None else []
        items_state[k] = {
            "history": hist,
            "lastAlertTs": 0,
            "lastAlertDiv": 0.0,
        }
    print(
        f"[state] Seeded baseline from data/prices.json "
        f"({sum(1 for v in items_state.values() if v['history'])}/7 items)"
    )
    return {"version": 1, "items": items_state}


def save_state(state_path: Path, state: dict) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def fetch_current_splits(
    active_league: str,
    div_rate: float,
    div_per_currency: dict[str, float],
    prev_prices_payload: dict,
) -> dict[str, dict]:
    """Fetch live Trade2 prices for Split Personality (Unid) + all 6 Starting Point variants."""
    if not up.ENABLE_TRADE2:
        return {}

    catalog = up.fetch_trade2_item_catalog()
    prev_item_links = prev_prices_payload.get("itemLinks") if isinstance(prev_prices_payload.get("itemLinks"), dict) else {}
    prev_var_links = prev_prices_payload.get("variantLinks") if isinstance(prev_prices_payload.get("variantLinks"), dict) else {}

    results: dict[str, dict] = {}
    blocked_all = False

    for tgt in SPLIT_TARGETS:
        key = tgt["key"]
        kind = tgt["kind"]
        if kind == "unid":
            raw_spec = dict(up.TRADE2_ITEM_TARGETS.get(key) or {"name": "Split Personality", "identified": False})
            spec = up.resolve_spec_with_catalog(raw_spec, catalog)
            url = up.build_trade2_web_url(
                active_league,
                name=spec.get("name"),
                item_type=spec.get("type"),
                identified=spec.get("identified"),
                corrupted=spec.get("corrupted"),
                ilvl_min=spec.get("ilvl_min"),
            )
            if not url and isinstance(prev_item_links.get(key), dict):
                url = str(prev_item_links[key].get("url") or "")
        else:
            raw_spec = dict(up.TRADE2_VARIANT_TARGETS.get(key) or {})
            if not raw_spec:
                continue
            spec = up.resolve_spec_with_catalog(raw_spec, catalog)
            url = str(prev_var_links.get(key) or "")
            if not url:
                url = up.build_trade2_web_url(
                    active_league,
                    name=spec.get("name") or "Split Personality",
                    item_type=spec.get("type"),
                    corrupted=spec.get("corrupted"),
                    stats_filters=spec.get("stats_filters"),
                )

        if blocked_all:
            continue

        default_mode = "unid" if kind == "unid" else "variant"
        fmt, tag, blocked, _ = up.fetch_trade2_item_price(
            active_league,
            spec,
            div_rate,
            div_per_currency,
            default_mode=default_mode,
        )
        if blocked:
            blocked_all = True
            print(f"WARNING: Trade2 API returned 403 on {key}; stopping remaining lookups")
            continue

        if fmt:
            p_div = row_to_div(fmt, div_rate)
            if p_div is not None:
                results[key] = {
                    "key": key,
                    "kind": kind,
                    "label": tgt["label"],
                    "div": p_div,
                    "price": fmt["price"],
                    "curr": fmt["curr"],
                    "src": tag,
                    "url": url,
                }
                print(f"[watch:{key}] {fmt['price']} {fmt['curr']} (~{p_div} Div) ({tag})")
        else:
            print(f"[watch:{key}] empty ({tag or 'no listings'})")

    return results


def evaluate_spikes(
    state: dict,
    live: dict[str, dict],
    now_ts: float,
    spike_mult: float,
    window_hours: float,
    min_gain_div: float,
    min_price_div: float,
    cooldown_hours: float,
    re_alert_mult: float,
) -> list[dict]:
    """Update rolling history and return list of triggered spike alerts."""
    items_state = state.setdefault("items", {})
    window_sec = window_hours * 3600.0
    cooldown_sec = cooldown_hours * 3600.0
    alerts: list[dict] = []

    for tgt in SPLIT_TARGETS:
        key = tgt["key"]
        entry = items_state.setdefault(key, {"history": [], "lastAlertTs": 0, "lastAlertDiv": 0.0})
        hist = [
            pt for pt in (entry.get("history") or [])
            if isinstance(pt, dict)
            and isinstance(pt.get("ts"), (int, float))
            and isinstance(pt.get("div"), (int, float))
            and pt["div"] > 0
            and (now_ts - float(pt["ts"])) <= HISTORY_RETENTION_SEC
        ]

        cur = live.get(key)
        if not cur:
            entry["history"] = hist
            continue

        cur_div = float(cur["div"])
        recent = [pt for pt in hist if 0 < (now_ts - float(pt["ts"])) <= window_sec]

        if recent:
            low_pt = min(recent, key=lambda pt: (float(pt["div"]), -float(pt["ts"])))
            base_div = float(low_pt["div"])
            base_ts = float(low_pt["ts"])
            ratio = cur_div / base_div if base_div > 0 else 0.0
            gain_div = cur_div - base_div

            last_alert_ts = float(entry.get("lastAlertTs") or 0)
            last_alert_div = float(entry.get("lastAlertDiv") or 0.0)
            in_cooldown = (now_ts - last_alert_ts) < cooldown_sec
            further_surge = last_alert_div > 0 and cur_div >= (last_alert_div * re_alert_mult)

            if (
                ratio >= spike_mult
                and gain_div >= min_gain_div
                and cur_div >= min_price_div
                and (not in_cooldown or further_surge)
            ):
                alerts.append({
                    "key": key,
                    "kind": cur["kind"],
                    "label": cur["label"],
                    "base_div": base_div,
                    "cur_div": cur_div,
                    "gain_div": gain_div,
                    "ratio": ratio,
                    "delta_sec": max(60.0, now_ts - base_ts),
                    "url": cur.get("url") or "",
                    "is_followup": bool(in_cooldown and further_surge),
                })
                entry["lastAlertTs"] = int(now_ts)
                entry["lastAlertDiv"] = cur_div

        hist.append({"ts": int(now_ts), "div": cur_div})
        entry["history"] = hist[-200:]

    return alerts


def send_telegram_html(bot_token: str, chat_id: str, html_text: str) -> bool:
    if not bot_token or not chat_id:
        print("WARNING: TG_BOT_TOKEN or TG_CHAT_ID is empty; skipping Telegram send")
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = json.dumps({
        "chat_id": chat_id,
        "text": html_text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8", errors="replace"))
            if body.get("ok"):
                print("[tg] Alert delivered successfully")
                return True
            print(f"WARNING: Telegram API error: {body}")
            return False
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")[:300]
        print(f"WARNING: Telegram HTTP {exc.code}: {err_body}")
        return False
    except Exception as exc:
        print(f"WARNING: Telegram request failed: {exc}")
        return False


def format_spike_message(alerts: list[dict], league: str, div_rate: float) -> str:
    lines = ["<b>🚀 Резкий рост Split Personality</b>", ""]
    for a in sorted(alerts, key=lambda x: (-x["ratio"], -x["cur_div"])):
        tag = "Unid" if a["kind"] == "unid" else "ID"
        lbl = html_lib.escape(a["label"])
        mult_s = f"×{a['ratio']:.2f}"
        age_s = fmt_age_ru(a["delta_sec"])
        extra = " (продолжает расти)" if a.get("is_followup") else ""
        link_part = f' · <a href="{html_lib.escape(a["url"], quote=True)}">Trade ↗</a>' if a.get("url") else ""
        lines.append(
            f"• <b>[{tag}] {lbl}</b>{extra}\n"
            f"  <code>{fmt_div(a['base_div'])} → {fmt_div(a['cur_div'])} Div</code> "
            f"(+{fmt_div(a['gain_div'])} Div, <b>{mult_s}</b> за {age_s}){link_part}"
        )
    lines.append("")
    lines.append(f"<i>{html_lib.escape(league)} · 1 Div ≈ {div_rate:.1f} Chaos</i>")
    return "\n".join(lines)


def format_snapshot_message(
    live: dict[str, dict],
    league: str,
    div_rate: float,
    spike_mult: float,
    window_hours: float,
    min_gain_div: float,
) -> str:
    lines = ["<b>✅ Тест чекера Split Personality</b>", ""]
    for tgt in SPLIT_TARGETS:
        cur = live.get(tgt["key"])
        lbl = html_lib.escape(tgt["label"])
        if cur:
            link_part = f' · <a href="{html_lib.escape(cur["url"], quote=True)}">Trade ↗</a>' if cur.get("url") else ""
            lines.append(f"• <b>{lbl}</b>: <code>{fmt_div(cur['div'])} Div</code>{link_part}")
        else:
            lines.append(f"• <b>{lbl}</b>: <code>—</code>")
    lines.append("")
    lines.append(
        f"<i>Триггер: ×{spike_mult:g} (+{min_gain_div:g}+ Div) за {window_hours:g}ч · "
        f"{html_lib.escape(league)} · 1 Div ≈ {div_rate:.1f}c</i>"
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone Split Personality x2 spike watcher with Telegram alerts.")
    parser.add_argument("--state", type=Path, default=Path("state/splits_history.json"), help="Rolling history state JSON path.")
    parser.add_argument("--test-notify", action="store_true", help="Send current Split Personality prices to Telegram as a test.")
    args = parser.parse_args()

    t0 = time.monotonic()
    now_ts = time.time()

    spike_mult = env_float("SPIKE_MULT", 2.0)
    window_hours = env_float("WINDOW_HOURS", 6.0)
    min_gain_div = env_float("MIN_GAIN_DIV", 4.0)
    min_price_div = env_float("MIN_PRICE_DIV", 6.0)
    cooldown_hours = env_float("COOLDOWN_HOURS", 3.0)
    re_alert_mult = env_float("RE_ALERT_MULT", 1.35)

    bot_token = os.environ.get("TG_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TG_CHAT_ID", "").strip()

    prev_prices = up.load_existing()
    prev_div = up.pick_number(prev_prices, ("divRate",))
    snap = up.fetch_poe_ninja_snapshot(prev_div, currency_only=True)
    league = snap["league"]
    div_rate = float(snap["div_rate"])

    state = load_state(args.state, prev_prices, div_rate, now_ts)
    live = fetch_current_splits(league, div_rate, snap["div_per_currency"], prev_prices)

    alerts = evaluate_spikes(
        state=state,
        live=live,
        now_ts=now_ts,
        spike_mult=spike_mult,
        window_hours=window_hours,
        min_gain_div=min_gain_div,
        min_price_div=min_price_div,
        cooldown_hours=cooldown_hours,
        re_alert_mult=re_alert_mult,
    )
    state["updatedAt"] = datetime.now(timezone.utc).isoformat()
    state["league"] = league
    state["divRate"] = div_rate
    save_state(args.state, state)

    if alerts:
        msg = format_spike_message(alerts, league, div_rate)
        print(f"[watch] {len(alerts)} spike(s) detected -> sending Telegram alert")
        send_telegram_html(bot_token, chat_id, msg)
    elif args.test_notify:
        msg = format_snapshot_message(live, league, div_rate, spike_mult, window_hours, min_gain_div)
        print("[watch] --test-notify enabled -> sending snapshot to Telegram")
        send_telegram_html(bot_token, chat_id, msg)
    else:
        print(
            f"[watch] No x{spike_mult:g} spikes in last {window_hours:g}h "
            f"(checked {len(live)}/7 items in {time.monotonic() - t0:.1f}s)"
        )


if __name__ == "__main__":
    main()
