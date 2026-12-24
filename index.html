<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PoE 2 — Boss Profit Calculator</title>
  <style>
    :root {
      --bg-main: #0c0b0e;
      --bg-panel: #151319;
      --bg-card: #1c1922;
      --bg-input: #100e14;
      --border: #2e2836;
      --border-gold: #5e4b2c;
      --gold: #d4af6a;
      --gold-bright: #f0cf8b;
      --gold-dim: #8a7246;
      --div-color: #e6c677;
      --chaos-color: #a9afb8;
      --text: #e6dfd5;
      --text-muted: #9a9085;
      --profit: #3ddc84;
      --profit-bg: rgba(61, 220, 132, 0.12);
      --loss: #f25c54;
      --loss-bg: rgba(242, 92, 84, 0.12);
      --warn: #f4b942;
      --warn-bg: rgba(244, 185, 66, 0.12);
      --poe-unique: #e29947;
      --poe-unique-border: #a3713c;
      --poe-gem: #4ad8cc;
      --poe-gem-border: #2c8f88;
      --poe-currency: #e6c684;
      --poe-currency-border: #a68b52;
      --poe-ui-border: #5c516b;
      --poe-mod: #8888ff;
      --poe-corrupted: #d92626;
      --poe-flavour: #c27634;
      --radius: 10px;
      --shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      background:
        radial-gradient(circle at 15% 0%, rgba(125, 86, 194, 0.14), transparent 38%),
        radial-gradient(circle at 85% 10%, rgba(212, 175, 106, 0.08), transparent 35%),
        var(--bg-main);
      color: var(--text);
      min-height: 100vh;
      line-height: 1.45;
      padding-bottom: 48px;
    }

    .topbar {
      position: sticky; top: 0; z-index: 20;
      background: rgba(12, 11, 14, 0.92); backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border); padding: 12px 20px;
    }
    .topbar-inner { max-width: 1380px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }
    .brand { display: flex; align-items: center; gap: 10px; }
    .brand-mark {
      width: 34px; height: 34px; border-radius: 8px;
      background: linear-gradient(135deg, #5e4b2c, #241931); border: 1px solid var(--gold);
      display: grid; place-items: center; font-weight: 800; color: var(--gold-bright); font-family: Georgia, serif; font-size: 16px;
    }
    .brand h1 { font-family: Georgia, "Times New Roman", serif; font-size: 18px; letter-spacing: 0.4px; color: var(--gold-bright); }
    .brand span { display: block; font-size: 11px; color: var(--text-muted); }

    .topbar-controls { display: flex; flex-wrap: wrap; align-items: center; gap: 9px; }

    .rate-box {
      display: inline-flex; align-items: center; gap: 4px; flex: 0 0 auto; width: auto;
      background: var(--bg-card); border: 1px solid var(--border-gold);
      border-radius: 6px; padding: 3px 7px; font-size: 11.5px; line-height: 1.2;
    }
    .rate-box label { color: var(--div-color); font-weight: 700; white-space: nowrap; font-size: 11.5px; }
    .rate-box input[type="number"] {
      width: 52px; flex: 0 0 52px; background: var(--bg-input); border: 1px solid var(--border);
      color: var(--text); border-radius: 4px; padding: 2px 4px; font-size: 11.5px; font-weight: 600; text-align: right;
    }
    .rate-box .chaos-lbl { color: var(--chaos-color); font-weight: 600; font-size: 11px; white-space: nowrap; }

    .btn {
      background: var(--bg-card); border: 1px solid var(--border); color: var(--text);
      padding: 7px 12px; border-radius: 8px; font-size: 13px; font-weight: 500;
      cursor: pointer; transition: all 0.15s ease; display: inline-flex; align-items: center; gap: 6px;
      white-space: nowrap;
    }
    .btn:hover { border-color: var(--gold); color: var(--gold-bright); background: #24202c; }
    .btn-sync { background: linear-gradient(180deg, #213748, #162431); border-color: #4d88b5; color: #a8dcff; font-weight: 600; }
    .btn-sync .sync-icon { display: inline-block; transition: transform 0.35s ease; }
    .btn-sync.spinning .sync-icon { transform: rotate(360deg); }
    .btn-danger-soft { background: rgba(242, 92, 84, 0.06); border: 1px solid rgba(242, 92, 84, 0.42); color: #e29691; }
    .btn-danger-soft:hover { background: rgba(242, 92, 84, 0.16); border-color: rgba(242, 92, 84, 0.75); color: #ffb4af; }

    .container {
      max-width: 1380px; margin: 18px auto 0; padding: 0 20px;
      display: grid; grid-template-columns: minmax(0, 1fr) 348px;
      gap: 18px; align-items: start;
    }
    @media (max-width: 1020px) { .container { grid-template-columns: 1fr; } }

    .panel { background: var(--bg-panel); border: 1px solid var(--border); border-radius: var(--radius); box-shadow: var(--shadow); padding: 16px; }
    .panel + .panel { margin-top: 14px; }
    .panel-header {
      display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;
      margin-bottom: 12px; padding-bottom: 9px; border-bottom: 1px solid var(--border);
    }
    .panel-title { font-family: Georgia, "Times New Roman", serif; font-size: 16px; color: var(--gold); letter-spacing: 0.3px; }
    .loot-panel-boss-meta { display: flex; align-items: baseline; flex-wrap: wrap; gap: 8px; }
    .panel-title.boss-hero-title { font-size: 17px; color: var(--gold-bright); letter-spacing: 0.3px; line-height: 1.2; }
    .boss-subtitle { font-size: 11px; color: var(--text-muted); }
    .loot-panel-tag {
      font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.65px;
      color: var(--text-muted); padding: 2px 7px; border-radius: 5px;
      background: var(--bg-card); border: 1px solid var(--border);
    }
    .loot-panel[data-boss="tangmazu"] { border-top: 2px solid rgba(162, 120, 224, 0.65); }
    .loot-panel[data-boss="arbiter"] { border-top: 2px solid rgba(235, 128, 52, 0.65); }
    .loot-panel[data-boss="divinity"] { border-top: 2px solid rgba(242, 209, 124, 0.7); }
    .loot-panel[data-boss="xesht"] { border-top: 2px solid rgba(204, 102, 232, 0.65); }
    .loot-panel[data-boss="bodach"] { border-top: 2px solid rgba(214, 78, 96, 0.65); }
    .loot-panel[data-boss="aberration"] { border-top: 2px solid rgba(76, 186, 224, 0.65); }
    .loot-panel[data-boss="kulemak"] { border-top: 2px solid rgba(86, 214, 124, 0.65); }
    .loot-panel[data-boss="sevira"] { border-top: 2px solid rgba(232, 68, 86, 0.7); }

    aside > .panel { padding: 12px; }
    aside > .panel .panel-header { margin-bottom: 9px; padding-bottom: 7px; }
    aside > .panel .panel-title { font-size: 14.5px; }

    /* Boss switcher 4x2 grid */
    .boss-tabs {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 7px; margin-bottom: 12px;
    }
    @media (max-width: 1180px) { .boss-tabs { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (max-width: 560px) { .boss-tabs { grid-template-columns: 1fr; } }

    .boss-tab {
      display: flex; flex-direction: column; justify-content: space-between; gap: 5px;
      background: var(--bg-panel); border: 1px solid var(--border); border-radius: 9px;
      padding: 8px 10px; cursor: pointer; text-align: left; color: var(--text); min-width: 0;
      transition: all 0.15s ease; box-shadow: 0 3px 12px rgba(0, 0, 0, 0.28);
    }
    .boss-tab:hover { border-color: var(--gold-dim); background: #1a1721; }
    .boss-tab.active {
      border-color: var(--gold);
      background: linear-gradient(135deg, rgba(212, 175, 106, 0.14), rgba(28, 25, 34, 0.96));
    }
    .boss-tab[data-boss-id="tangmazu"].active { border-color: rgba(176, 134, 240, 0.8); background: linear-gradient(135deg, rgba(138, 88, 214, 0.18), rgba(24, 20, 32, 0.96)); }
    .boss-tab[data-boss-id="arbiter"].active { border-color: rgba(235, 138, 62, 0.8); background: linear-gradient(135deg, rgba(220, 96, 26, 0.18), rgba(28, 20, 18, 0.96)); }
    .boss-tab[data-boss-id="divinity"].active { border-color: rgba(242, 209, 124, 0.82); background: linear-gradient(135deg, rgba(224, 186, 92, 0.18), rgba(28, 24, 18, 0.96)); }
    .boss-tab[data-boss-id="xesht"].active { border-color: rgba(204, 102, 232, 0.8); background: linear-gradient(135deg, rgba(168, 62, 204, 0.18), rgba(26, 18, 32, 0.96)); }
    .boss-tab[data-boss-id="bodach"].active { border-color: rgba(214, 78, 96, 0.8); background: linear-gradient(135deg, rgba(178, 48, 72, 0.18), rgba(28, 18, 22, 0.96)); }
    .boss-tab[data-boss-id="aberration"].active { border-color: rgba(76, 186, 224, 0.8); background: linear-gradient(135deg, rgba(48, 146, 192, 0.18), rgba(16, 24, 30, 0.96)); }
    .boss-tab[data-boss-id="kulemak"].active { border-color: rgba(86, 214, 124, 0.8); background: linear-gradient(135deg, rgba(52, 168, 92, 0.18), rgba(16, 26, 20, 0.96)); }
    .boss-tab[data-boss-id="sevira"].active { border-color: rgba(232, 68, 86, 0.82); background: linear-gradient(135deg, rgba(196, 38, 56, 0.2), rgba(28, 16, 18, 0.96)); }

    .boss-tab-top { display: flex; align-items: center; gap: 7px; min-width: 0; }
    .boss-tab-bottom { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .boss-tab-icon {
      width: 24px; height: 24px; flex-shrink: 0; border-radius: 5px;
      background: var(--bg-card); border: 1px solid var(--border); overflow: hidden;
      display: flex; align-items: center; justify-content: center; padding: 1px;
    }
    .boss-tab-icon img { width: 100%; height: 100%; object-fit: contain; border-radius: 4px; }
    .boss-tab-name {
      font-family: Georgia, "Times New Roman", serif; font-size: 12.5px; font-weight: 700;
      color: var(--gold-bright); line-height: 1.15;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .boss-tab-sub { font-size: 9.5px; color: var(--text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .boss-tab-profit {
      font-size: 11px; font-weight: 700; font-variant-numeric: tabular-nums; white-space: nowrap;
      padding: 1px 6px; border-radius: 5px; background: var(--bg-card); border: 1px solid var(--border);
    }
    .icon-fallback {
      width: 100%; height: 100%; display: grid; place-items: center;
      font-size: 10px; font-weight: 800; letter-spacing: 0.3px; border-radius: 4px;
      background: radial-gradient(circle at 40% 35%, rgba(212, 175, 106, 0.22), rgba(20, 17, 26, 0.95));
      border: 1px solid rgba(212, 175, 106, 0.35); color: var(--gold-bright);
      font-family: Georgia, serif;
    }
    .icon-fallback.rarity-unique { color: #e8a75b; border-color: rgba(226, 153, 71, 0.45); background: radial-gradient(circle, rgba(226, 153, 71, 0.22), rgba(28, 18, 12, 0.95)); }
    .icon-fallback.rarity-gem { color: #6ef0e5; border-color: rgba(74, 216, 204, 0.45); background: radial-gradient(circle, rgba(74, 216, 204, 0.22), rgba(12, 26, 28, 0.95)); }
    .icon-fallback.rarity-currency { color: #f0cf8b; border-color: rgba(230, 198, 132, 0.45); background: radial-gradient(circle, rgba(230, 198, 132, 0.2), rgba(26, 22, 14, 0.95)); }
    .boss-tab-profit.pos { color: var(--profit); border-color: rgba(61, 220, 132, 0.35); background: rgba(61, 220, 132, 0.08); }
    .boss-tab-profit.neg { color: var(--loss); border-color: rgba(242, 92, 84, 0.35); background: rgba(242, 92, 84, 0.08); }
    .boss-tab-profit.neutral { color: var(--warn); border-color: rgba(244, 185, 66, 0.35); background: rgba(244, 185, 66, 0.08); }

    /* Compact Entry Fragments block in right panel */
    .entry-sidebar-box {
      margin-bottom: 8px; padding: 7px 8px;
      border-radius: 8px; background: var(--bg-card); border: 1px solid var(--border);
    }
    .entry-sidebar-head {
      display: flex; align-items: center; justify-content: space-between; gap: 6px;
      margin-bottom: 6px;
    }
    .entry-sidebar-title {
      font-size: 9.5px; text-transform: uppercase; letter-spacing: 0.55px;
      color: var(--text-muted); font-weight: 700;
    }
    .entry-sidebar-total {
      font-size: 10.5px; font-weight: 700; color: var(--div-color); font-variant-numeric: tabular-nums;
    }
    .entry-list { display: flex; flex-direction: column; gap: 5px; }
    .entry-row {
      display: grid; grid-template-columns: auto minmax(0, 1fr) auto 86px;
      align-items: center; gap: 6px; width: 100%;
      background: var(--bg-panel); border: 1px solid rgba(94, 75, 44, 0.45);
      border-radius: 7px; padding: 4px 6px;
    }
    .entry-row .item-cell { gap: 6px; min-width: 0; }
    .entry-row .item-thumb { width: 22px; height: 22px; }
    .entry-row .item-thumb img { max-width: 22px; max-height: 22px; }
    .entry-row .item-name-text { font-size: 11.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .entry-row .item-trade-link { font-size: 9.5px; }
    .entry-qty {
      font-size: 10px; font-weight: 700; color: var(--gold);
      background: rgba(212, 175, 106, 0.12); border: 1px solid rgba(212, 175, 106, 0.28);
      border-radius: 4px; padding: 1px 4px;
    }
    .entry-price-stack { display: flex; flex-direction: column; align-items: flex-end; gap: 1px; }
    .entry-price-stack .input-group { width: 86px; }
    .entry-price-stack input { width: 46px; text-align: right; padding: 2px 4px; font-size: 11.5px; font-weight: 600; }
    .entry-row .curr-toggle { min-width: 40px; font-size: 9.5px; padding: 0 4px; }
    .entry-sub-hint { font-size: 9.5px; color: var(--chaos-color); line-height: 1.1; white-space: nowrap; }
    .entry-sub-hint.is-div { color: var(--div-color); }

    /* Compact horizontal Atlas Master cards */
    .masters-stack { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin: 8px 0; }
    .master-btn {
      position: relative; display: flex; flex-direction: row; align-items: center; justify-content: flex-start;
      width: 100%; text-align: left; gap: 8px; padding: 8px 9px; min-height: 60px;
      background: var(--bg-card); border: 1px solid var(--border); border-radius: 9px;
      cursor: pointer; color: var(--text); transition: all 0.16s ease;
    }
    .master-btn:hover { border-color: var(--gold-dim); background: #221e2a; }
    .master-btn.doryani.active { background: linear-gradient(135deg, rgba(163, 92, 42, 0.24), rgba(32, 20, 18, 0.92)); border-color: var(--poe-unique); }
    .master-btn.jado.active { background: linear-gradient(135deg, rgba(44, 143, 136, 0.25), rgba(16, 28, 32, 0.92)); border-color: var(--poe-gem); }
    .master-avatar {
      width: 44px; height: 44px; border-radius: 8px; flex-shrink: 0; border: 1px solid rgba(255, 255, 255, 0.09);
      background: radial-gradient(circle at 50% 45%, #262030, #0e0c12); overflow: hidden;
      display: flex; align-items: center; justify-content: center; padding: 2px;
    }
    .master-avatar img { width: 100%; height: 100%; object-fit: contain; }
    .master-info { flex: 1 1 auto; min-width: 0; padding-right: 14px; }
    .master-top-line { display: flex; align-items: baseline; justify-content: flex-start; gap: 4px; }
    .master-name { font-family: Georgia, "Times New Roman", serif; font-size: 12.5px; font-weight: 700; color: var(--gold-bright); line-height: 1.15; }
    .master-effect { font-size: 10px; color: var(--text-muted); margin-top: 2px; line-height: 1.2; }
    .master-boost { display: block; font-size: 11px; font-weight: 800; color: var(--text); }
    .master-btn.doryani.active .master-boost { color: #f4b668; }
    .master-btn.jado.active .master-boost { color: #6ef0e5; }
    .master-sub { display: block; font-size: 9.5px; color: var(--text-muted); white-space: nowrap; }
    .master-status {
      position: absolute; top: 5px; right: 5px;
      font-size: 8px; font-weight: 800; letter-spacing: 0.45px; text-transform: uppercase;
      padding: 1px 5px; border-radius: 999px; background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border); color: var(--text-muted);
    }
    .master-btn.doryani.active .master-status { background: rgba(226, 153, 71, 0.2); border-color: rgba(226, 153, 71, 0.55); color: #f4b668; }
    .master-btn.jado.active .master-status { background: rgba(74, 216, 204, 0.2); border-color: rgba(74, 216, 204, 0.55); color: #6ef0e5; }

    /* Compact Ignore Drops widget inside Loot Table */
    .ignore-compact {
      margin-top: 10px; padding-top: 9px; border-top: 1px solid var(--border);
      display: flex; flex-direction: column; align-items: flex-start; gap: 5px;
    }
    .ignore-top-row {
      display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
      font-size: 11.5px; color: var(--text-muted);
    }
    .ignore-top-row label { font-weight: 600; color: var(--text); font-size: 11.5px; }
    .ignore-top-row input[type="number"] {
      width: 44px; flex: 0 0 44px; padding: 2px 4px; font-size: 11.5px; font-weight: 600;
      text-align: center; border-radius: 5px;
    }
    .ignore-unit { font-size: 11px; font-weight: 700; color: var(--chaos-color); }
    .ignore-count { font-size: 10.5px; color: var(--gold); margin-left: 4px; }
    .ignore-presets { display: flex; align-items: center; gap: 4px; }
    .ignore-preset-btn {
      background: var(--bg-card); border: 1px solid var(--border); color: var(--text-muted);
      font-size: 10.5px; font-weight: 600; padding: 2px 7px; border-radius: 5px; cursor: pointer;
      transition: all 0.12s ease;
    }
    .ignore-preset-btn:hover { border-color: var(--gold-dim); color: var(--gold-bright); }
    .ignore-preset-btn.active { background: rgba(212, 175, 106, 0.16); border-color: var(--gold); color: var(--gold-bright); }

    .input-group { display: flex; align-items: stretch; }
    input[type="text"], input[type="number"] {
      background: var(--bg-input); border: 1px solid var(--border); color: var(--text);
      border-radius: 7px; padding: 7px 9px; font-size: 13px; width: 100%; font-family: inherit;
    }
    input[type="number"]::-webkit-outer-spin-button, input[type="number"]::-webkit-inner-spin-button { -webkit-appearance: none; margin: 0; }
    input[type="number"] { -moz-appearance: textfield; }
    .input-group input { border-top-right-radius: 0; border-bottom-right-radius: 0; }

    .curr-toggle {
      background: var(--bg-card); border: 1px solid var(--border); border-left: none;
      border-top-right-radius: 7px; border-bottom-right-radius: 7px;
      color: var(--div-color); font-weight: 700; font-size: 11px; padding: 0 6px; cursor: pointer; min-width: 44px;
    }
    .curr-toggle.chaos { color: var(--chaos-color); }

    .table-wrap { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: 13px; }
    thead th { text-align: left; font-size: 11px; text-transform: uppercase; letter-spacing: 0.6px; color: var(--text-muted); padding: 8px 6px; border-bottom: 1px solid var(--border); }
    tbody tr { border-bottom: 1px solid rgba(46, 40, 54, 0.55); }
    tbody tr.group-row { background: rgba(212, 175, 106, 0.05); border-bottom: 1px solid var(--border); }
    tbody tr.group-row td { padding: 7px 8px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.7px; color: var(--gold); }
    .group-boost-inline { color: var(--profit); font-weight: 800; }
    tbody tr.item-row.has-variants { border-bottom: none; }
    tbody td { padding: 8px 5px; vertical-align: middle; }
    .td-name { min-width: 245px; }
    .name-row-flex { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; }

    .item-cell { display: inline-flex; align-items: center; gap: 9px; cursor: pointer; text-decoration: none; color: inherit; }
    .item-thumb { width: 32px; height: 32px; flex-shrink: 0; display: flex; align-items: center; justify-content: center; overflow: hidden; }
    .item-thumb img { max-width: 32px; max-height: 32px; object-fit: contain; }
    .item-name-text { font-weight: 600; font-size: 13.5px; border-bottom: 1px solid transparent; transition: border-color 0.12s, filter 0.12s; }
    .item-cell:hover .item-name-text { border-bottom-color: currentColor; filter: brightness(1.15); }
    .item-name-text.rarity-unique { color: #9fc5f8; }
    .item-name-text.rarity-gem { color: #7aeae0; }
    .item-name-text.rarity-currency { color: #efd192; }
    .item-note-inline { font-size: 10.5px; font-weight: 600; color: var(--gold); opacity: 0.9; }
    .item-trade-link { font-size: 10.5px; color: var(--text-muted); text-decoration: none; white-space: nowrap; }
    .item-trade-link:hover { color: var(--gold-bright); text-decoration: underline; }

    .td-price { white-space: nowrap; }
    .price-cell-wrap { display: inline-flex; align-items: center; gap: 5px; }
    .price-cell-wrap .input-group { width: 92px; flex-shrink: 0; }
    .price-cell-wrap input { width: 48px; padding: 4px 5px; font-size: 12.5px; text-align: right; }

    .disable-btn {
      background: rgba(242, 92, 84, 0.05); border: 1px solid rgba(242, 92, 84, 0.42); color: #df8e89;
      font-size: 10px; font-weight: 600; padding: 3px 6px; border-radius: 5px; cursor: pointer;
    }
    .disable-btn.enable-mode { background: rgba(61, 220, 132, 0.06); border-color: rgba(61, 220, 132, 0.36); color: #7cd8a5; }

    .td-chance { width: 78px; text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
    .chance-main { font-size: 12.5px; font-weight: 600; color: var(--text); }
    .chance-main.boosted { color: var(--profit); }
    .chance-base { display: block; font-size: 10px; color: var(--text-muted); }

    .td-ev { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; min-width: 76px; }
    .ev-main { font-weight: 500; font-size: 11.5px; color: var(--div-color); opacity: 0.88; }
    .ev-ignored { font-size: 10px; color: #6b645e; font-weight: 500; letter-spacing: 0.2px; }
    .ev-ignored.is-manual { color: #b56c67; }

    tbody tr.item-row.low-value { background: rgba(7, 6, 10, 0.62); opacity: 0.56; }
    tbody tr.item-row.low-value td { padding: 3px 5px; }
    tbody tr.item-row.low-value .item-thumb { width: 20px; height: 20px; }
    tbody tr.item-row.low-value .item-thumb img { max-width: 20px; max-height: 20px; filter: grayscale(95%) brightness(0.62); }
    tbody tr.item-row.low-value .item-name-text { color: #827b74 !important; font-size: 11.5px; }
    tbody tr.item-row.low-value .price-cell-wrap .input-group { width: 88px; }
    tbody tr.item-row.low-value .price-cell-wrap input { width: 46px; height: 22px; font-size: 10.5px; color: #827b74; }
    tbody tr.item-row.low-value .curr-toggle { height: 22px; font-size: 10px; min-width: 42px; color: #827b74; }
    tbody tr.item-row.low-value .chance-base { display: none !important; }
    tbody tr.item-row.low-value .chance-main, tbody tr.item-row.low-value .chance-main.boosted { font-size: 10.5px; font-weight: 500; color: #827b74 !important; }
    tbody tr.item-row.low-value .ev-main { display: none; }
    tbody tr.item-row.low-value .item-note-inline { color: #7a736c; font-size: 10px; font-weight: 500; }
    tbody tr.item-row.low-value .variant-toggle-btn {
      color: #827b74; border-color: rgba(130, 123, 116, 0.28); background: rgba(255, 255, 255, 0.03);
    }
    tbody tr.item-row.low-value .variant-toggle-btn:hover { color: var(--gold); border-color: rgba(212, 175, 106, 0.35); }

    tbody tr.variants-row { background: rgba(16, 14, 21, 0.62); }
    tbody tr.variants-row.low-value { background: rgba(9, 8, 12, 0.58); }
    tbody tr.variants-row.low-value .variants-list { border-left-color: rgba(130, 123, 116, 0.22); }
    tbody tr.variants-row.low-value .variant-link { opacity: 0.68; }
    tbody tr.variants-row.low-value .variant-link:hover { opacity: 1; }
    tbody tr.variants-row td { padding: 0 10px 0 34px; }
    .variant-right { display: inline-flex; align-items: center; gap: 8px; flex-shrink: 0; }
    .variant-price {
      font-size: 11px; font-weight: 700; font-variant-numeric: tabular-nums;
      padding: 1px 6px; border-radius: 4px;
      background: rgba(16, 14, 20, 0.85); border: 1px solid rgba(255, 255, 255, 0.1);
      color: var(--text-muted); white-space: nowrap;
    }
    .variant-price.is-div { color: var(--div-color); border-color: rgba(230, 198, 119, 0.34); }
    .variant-price.is-chaos { color: var(--chaos-color); border-color: rgba(169, 175, 184, 0.28); }
    .variant-price.is-empty { opacity: 0.45; }
    .variant-trade-lbl { font-size: 10.5px; color: var(--text-muted); }
    .variants-collapse {
      display: grid; grid-template-rows: 1fr; opacity: 1; transform: translateY(0);
      transition: grid-template-rows 0.26s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.22s ease, transform 0.26s cubic-bezier(0.22, 1, 0.36, 1), padding 0.26s ease;
      padding: 2px 0 8px;
    }
    .variants-collapse.is-collapsed { grid-template-rows: 0fr; opacity: 0; transform: translateY(-6px); padding: 0; pointer-events: none; }
    .variants-collapse-inner { overflow: hidden; }
    .variants-list { display: flex; flex-direction: column; gap: 2px; border-left: 2px solid rgba(212, 175, 106, 0.25); padding-left: 9px; }
    .variant-link {
      display: flex; align-items: center; justify-content: space-between; gap: 10px;
      padding: 3px 8px; border-radius: 4px; background: rgba(255, 255, 255, 0.018);
      border: 1px solid rgba(46, 40, 54, 0.55); border-left-width: 2px;
      color: #cfc7be; text-decoration: none; font-size: 11.5px;
      transition: transform 0.16s ease, background 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease, color 0.16s ease;
    }
    .variant-link:hover { transform: translateX(4px); }
    .variant-link.cls-shadow { border-left-color: #a870e0; color: #d2adf7; background: rgba(168, 112, 224, 0.05); }
    .variant-link.cls-shadow:hover { background: rgba(168, 112, 224, 0.18); border-color: rgba(168, 112, 224, 0.68); color: #ecd9ff; box-shadow: 0 0 12px rgba(168, 112, 224, 0.25); }
    .variant-link.cls-ranger { border-left-color: #46c478; color: #82e3a8; background: rgba(70, 196, 120, 0.045); }
    .variant-link.cls-ranger:hover { background: rgba(70, 196, 120, 0.16); border-color: rgba(70, 196, 120, 0.65); color: #b8f5d0; box-shadow: 0 0 12px rgba(70, 196, 120, 0.22); }
    .variant-link.cls-warrior { border-left-color: #d95d57; color: #f0958f; background: rgba(217, 93, 87, 0.045); }
    .variant-link.cls-warrior:hover { background: rgba(217, 93, 87, 0.16); border-color: rgba(217, 93, 87, 0.65); color: #ffc2bd; box-shadow: 0 0 12px rgba(217, 93, 87, 0.22); }
    .variant-link.cls-sorceress { border-left-color: #5b93f0; color: #9ec2ff; background: rgba(91, 147, 240, 0.05); }
    .variant-link.cls-sorceress:hover { background: rgba(91, 147, 240, 0.18); border-color: rgba(91, 147, 240, 0.68); color: #d1e3ff; box-shadow: 0 0 12px rgba(91, 147, 240, 0.25); }
    .variant-link.cls-mercenary { border-left-color: #e09145; color: #f2be83; background: rgba(224, 145, 69, 0.045); }
    .variant-link.cls-mercenary:hover { background: rgba(224, 145, 69, 0.16); border-color: rgba(224, 145, 69, 0.65); color: #ffdfb8; box-shadow: 0 0 12px rgba(224, 145, 69, 0.22); }
    .variant-link.cls-templar { border-left-color: #e6c677; color: #f3dc9e; background: rgba(230, 198, 119, 0.05); }
    .variant-link.cls-templar:hover { background: rgba(230, 198, 119, 0.18); border-color: rgba(230, 198, 119, 0.68); color: #fff0c2; box-shadow: 0 0 12px rgba(230, 198, 119, 0.24); }
    .variant-link.cls-raven { border-left-color: #c87dff; color: #e6c2ff; background: rgba(200, 125, 255, 0.08); }
    .variant-link.cls-raven:hover { background: rgba(200, 125, 255, 0.22); border-color: rgba(200, 125, 255, 0.72); color: #f6e7ff; box-shadow: 0 0 14px rgba(200, 125, 255, 0.28); }
    .variant-link.cls-cm-massive { border-left-color: #f0c259; color: #f8d98b; background: rgba(240, 194, 89, 0.08); }
    .variant-link.cls-cm-massive:hover { background: rgba(240, 194, 89, 0.22); border-color: rgba(240, 194, 89, 0.75); color: #fff2c4; box-shadow: 0 0 14px rgba(240, 194, 89, 0.28); }
    .variant-link.cls-cm-verylarge { border-left-color: #c87dff; color: #e4beff; background: rgba(200, 125, 255, 0.06); }
    .variant-link.cls-cm-verylarge:hover { background: rgba(200, 125, 255, 0.2); border-color: rgba(200, 125, 255, 0.7); color: #f5e3ff; }
    .variant-link.cls-cm-large { border-left-color: #5b93f0; color: #9ec2ff; background: rgba(91, 147, 240, 0.055); }
    .variant-link.cls-cm-large:hover { background: rgba(91, 147, 240, 0.18); border-color: rgba(91, 147, 240, 0.68); color: #d1e3ff; }
    .variant-link.cls-cm-medlarge { border-left-color: #4ad8cc; color: #8af0e6; background: rgba(74, 216, 204, 0.05); }
    .variant-link.cls-cm-medlarge:hover { background: rgba(74, 216, 204, 0.17); border-color: rgba(74, 216, 204, 0.65); color: #c7fff9; }
    .variant-link.cls-cm-medium { border-left-color: #e09145; color: #f2be83; background: rgba(224, 145, 69, 0.045); }
    .variant-link.cls-cm-medium:hover { background: rgba(224, 145, 69, 0.16); border-color: rgba(224, 145, 69, 0.65); color: #ffdfb8; }
    .variant-link.cls-cm-small { border-left-color: #8c8496; color: #bfb8c7; background: rgba(140, 132, 150, 0.04); }
    .variant-link.cls-cm-small:hover { background: rgba(140, 132, 150, 0.15); border-color: rgba(140, 132, 150, 0.55); color: #e6e0ed; }

    .variant-toggle-btn { background: rgba(212, 175, 106, 0.07); border: 1px solid rgba(212, 175, 106, 0.22); color: var(--gold); font-size: 10px; padding: 1px 5px; border-radius: 4px; cursor: pointer; }

    .hint { font-size: 12px; color: var(--text-muted); }

    .verdict-banner { border-radius: 9px; padding: 8px 10px; display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; border: 1px solid var(--border); }
    .verdict-banner.profit { background: var(--profit-bg); border-color: rgba(61, 220, 132, 0.4); }
    .verdict-banner.loss { background: var(--loss-bg); border-color: rgba(242, 92, 84, 0.4); }
    .verdict-banner.neutral { background: var(--warn-bg); border-color: rgba(244, 185, 66, 0.4); }
    .verdict-label { font-size: 9.5px; text-transform: uppercase; letter-spacing: 0.6px; color: var(--text-muted); font-weight: 600; }
    .verdict-value { font-size: 17.5px; font-weight: 700; font-variant-numeric: tabular-nums; line-height: 1.2; }
    .verdict-banner.profit .verdict-value { color: var(--profit); }
    .verdict-banner.loss .verdict-value { color: var(--loss); }
    .verdict-banner.neutral .verdict-value { color: var(--warn); }
    .verdict-pill { font-size: 9.5px; font-weight: 700; padding: 2px 6px; border-radius: 999px; text-transform: uppercase; }
    #hourlyTotalCostLine { font-size: 9.5px !important; }

    .kpi-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 5px; margin-bottom: 0; }
    .kpi { background: var(--bg-card); border: 1px solid var(--border); border-radius: 8px; padding: 6px 5px; }
    .kpi-label { font-size: 9.5px; font-weight: 600; color: var(--text-muted); }
    .kpi-val { font-size: 11.5px; font-weight: 700; font-variant-numeric: tabular-nums; color: var(--div-color); margin-top: 2px; }
    .kpi-sub { font-size: 9px; color: var(--text-muted); margin-top: 1px; font-variant-numeric: tabular-nums; }
    .kpi-input-wrap { display: flex; align-items: center; gap: 3px; margin-top: 3px; }
    .kpi-input-wrap input { width: 100%; min-width: 0; padding: 2px 4px; font-size: 11.5px; font-weight: 600; text-align: right; border-radius: 5px; }
    .kpi-unit { font-size: 9.5px; color: var(--text-muted); font-weight: 600; flex-shrink: 0; }
    .pos { color: var(--profit) !important; }
    .neg { color: var(--loss) !important; }
    .div-txt { color: var(--div-color) !important; }

    /* Compact Session & Profit Chance section */
    .sim-divider { height: 1px; background: var(--border); margin: 7px 0; }
    .sim-controls { display: flex; align-items: center; gap: 5px; margin-bottom: 7px; }
    .sim-controls input[type="range"] { flex: 1; min-width: 0; accent-color: var(--gold); height: 4px; }
    .sim-controls input[type="number"] { width: 48px; flex: 0 0 48px; text-align: center; padding: 2px 3px; font-size: 11.5px; }
    #simDurationHint { font-size: 10px !important; white-space: nowrap; }
    .sim-summary {
      background: var(--bg-card); border: 1px solid var(--border); border-radius: 7px;
      padding: 5px 5px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 4px;
      margin-bottom: 7px; text-align: center;
    }
    .sim-summary .s-lbl { font-size: 9px; color: var(--text-muted); }
    .sim-summary .s-val { font-size: 10.5px; font-weight: 700; font-variant-numeric: tabular-nums; margin-top: 1px; white-space: nowrap; }

    .milestones-wrap { margin-top: 6px; }
    .milestones-head { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 5px; }
    .milestones-title { font-size: 10px; text-transform: uppercase; letter-spacing: 0.45px; color: var(--text-muted); font-weight: 600; }
    .formula-btn {
      background: rgba(212, 175, 106, 0.08); border: 1px solid rgba(212, 175, 106, 0.35); color: var(--gold-bright);
      font-size: 9.5px; font-weight: 600; padding: 2px 6px; border-radius: 999px; cursor: pointer;
      transition: background 0.14s ease, border-color 0.14s ease; white-space: nowrap;
    }
    .formula-btn:hover, .formula-btn.active { background: rgba(212, 175, 106, 0.2); border-color: var(--gold); }
    .formula-box {
      display: none; margin-bottom: 6px; padding: 7px 8px; border-radius: 7px;
      background: #121017; border: 1px solid var(--border-gold); font-size: 10px; line-height: 1.4; color: #d7cfc4;
      overflow-wrap: anywhere;
    }
    .formula-box.open { display: block; }
    .formula-box code { color: var(--gold-bright); font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 9.5px; }
    .formula-row { margin-top: 4px; padding-top: 4px; border-top: 1px dashed rgba(94, 75, 44, 0.45); }
    .formula-note { margin-top: 3px; font-size: 9.5px; color: var(--text-muted); }

    .milestones-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 4px; }
    .milestone-card {
      background: var(--bg-card); border: 1px solid var(--border); border-radius: 6px;
      padding: 4px 3px; text-align: center; cursor: pointer; transition: border-color 0.14s ease, background 0.14s ease;
    }
    .milestone-card:hover { border-color: var(--gold-dim); background: #23202b; }
    .milestone-card.active { border-color: var(--gold); background: rgba(212, 175, 106, 0.08); }
    .milestone-top { font-size: 9px; color: var(--text-muted); font-weight: 600; white-space: nowrap; }
    .milestone-net { font-size: 10.5px; font-weight: 700; font-variant-numeric: tabular-nums; margin-top: 1px; line-height: 1.2; }
    .milestone-prob { font-size: 9.5px; font-weight: 600; color: var(--text-muted); font-variant-numeric: tabular-nums; line-height: 1.2; }

    .poe-tooltip {
      position: fixed; z-index: 999; width: 396px; max-width: calc(100vw - 24px); max-height: calc(100vh - 24px); overflow-y: auto;
      background: linear-gradient(180deg, rgba(35, 24, 18, 0.96) 0%, rgba(16, 13, 12, 0.97) 58%, rgba(13, 11, 11, 0.98) 100%);
      border: 1px solid #9e713e; border-radius: 2px; pointer-events: none; opacity: 0; text-align: center;
      box-shadow: 0 18px 50px rgba(0, 0, 0, 0.88), inset 0 0 0 1px rgba(0, 0, 0, 0.6);
      transition: opacity 0.1s ease, transform 0.1s ease;
    }
    .poe-tooltip.visible { opacity: 1; }
    .poe-tooltip.rarity-unique { border-color: var(--poe-unique-border); background: linear-gradient(180deg, rgba(46, 29, 19, 0.96) 0%, rgba(19, 14, 12, 0.97) 52%, rgba(14, 11, 10, 0.98) 100%); }
    .poe-tooltip.rarity-gem { border-color: var(--poe-gem-border); background: linear-gradient(180deg, rgba(16, 40, 42, 0.96) 0%, rgba(11, 18, 20, 0.97) 52%, rgba(10, 13, 15, 0.98) 100%); }
    .poe-tooltip.rarity-currency { border-color: var(--poe-currency-border); background: linear-gradient(180deg, rgba(44, 36, 21, 0.96) 0%, rgba(19, 16, 12, 0.97) 52%, rgba(13, 11, 10, 0.98) 100%); }
    .poe-tooltip.rarity-ui { width: 330px; border-color: var(--poe-ui-border); background: linear-gradient(180deg, rgba(30, 26, 38, 0.97) 0%, rgba(15, 13, 19, 0.98) 100%); }
    .tt-header { padding: 10px 18px 9px; border-bottom: 1px solid #9e713e; }
    .poe-tooltip.rarity-unique .tt-header { background: linear-gradient(180deg, rgba(112, 68, 30, 0.42), rgba(74, 43, 18, 0.48)); border-bottom-color: var(--poe-unique-border); }
    .poe-tooltip.rarity-gem .tt-header { background: linear-gradient(180deg, rgba(24, 92, 90, 0.42), rgba(14, 56, 56, 0.48)); border-bottom-color: var(--poe-gem-border); }
    .poe-tooltip.rarity-currency .tt-header { background: linear-gradient(180deg, rgba(110, 88, 44, 0.42), rgba(66, 52, 24, 0.48)); border-bottom-color: var(--poe-currency-border); }
    .poe-tooltip.rarity-ui .tt-header { background: linear-gradient(180deg, rgba(64, 54, 82, 0.45), rgba(36, 30, 48, 0.5)); border-bottom-color: var(--poe-ui-border); padding: 8px 14px; }
    .tt-name { font-size: 17px; font-weight: 700; color: var(--poe-unique); }
    .poe-tooltip.rarity-gem .tt-name { color: var(--poe-gem); }
    .poe-tooltip.rarity-currency .tt-name { color: var(--poe-currency); }
    .poe-tooltip.rarity-ui .tt-name { font-size: 13.5px; color: var(--gold-bright); }
    .tt-content { padding: 11px 18px 16px; font-size: 13.5px; }
    .tt-props { color: #a69d95; font-size: 13px; margin-bottom: 6px; }
    .tt-req { margin-top: 7px; color: #a69d95; font-size: 13px; }
    .tt-req strong { color: #ece6df; }
    .tt-implicit { margin-top: 8px; color: var(--poe-mod); font-size: 13px; }
    .tt-mods { margin-top: 8px; color: var(--poe-mod); }
    .tt-mods .mod-corrupted { color: var(--poe-corrupted); font-weight: 600; margin-top: 4px; }
    .tt-kw { text-decoration: underline; text-decoration-style: dotted; text-underline-offset: 2px; text-decoration-color: rgba(165, 165, 255, 0.55); }
    .tt-art-bottom { margin-top: 12px; display: flex; justify-content: center; }
    .tt-art-bottom img { max-width: 110px; max-height: 110px; object-fit: contain; }

    .toast {
      position: fixed; bottom: 20px; right: 20px; background: #231f2b; border: 1px solid var(--gold);
      color: var(--gold-bright); padding: 10px 14px; border-radius: 8px; font-size: 13px; opacity: 0; pointer-events: none;
    }
    .toast.show { opacity: 1; }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand">
        <div class="brand-mark">II</div>
        <div>
          <h1>PoE 2 Boss Profit Calc</h1>
          <span>Conquerors of Wraeclast — Pinnacle Boss EV &amp; Profit Calculator</span>
        </div>
      </div>
      <div class="topbar-controls">
        <div class="rate-box">
          <label for="divRate">1 Div =</label>
          <input type="number" id="divRate" min="1" step="0.1" value="27.6" />
          <span class="chaos-lbl">Chaos</span>
        </div>
        <button class="btn btn-sync" id="btnSyncPrices"><span class="sync-icon">&#8635;</span> Sync Prices</button>
        <button class="btn btn-danger-soft" id="btnReset">Reset</button>
      </div>
    </div>
  </header>

  <main class="container">
    <section>
      <div class="boss-tabs" id="bossTabs"></div>

      <div class="panel loot-panel" id="lootPanel" data-boss="tangmazu">
        <div class="panel-header">
          <div class="loot-panel-boss-meta">
            <div class="panel-title boss-hero-title" id="bossTitleHeader">The Raven Trickster</div>
            <div class="boss-subtitle" id="bossSubtitle"></div>
          </div>
          <span class="loot-panel-tag">Loot Table</span>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Price</th>
                <th style="text-align:right;">Drop %</th>
                <th style="text-align:right;">EV / Kill</th>
              </tr>
            </thead>
            <tbody id="lootBody"></tbody>
          </table>
        </div>

        <div class="ignore-compact">
          <div class="ignore-top-row">
            <label for="dimThreshold">Ignore drops under</label>
            <input type="number" id="dimThreshold" min="0" step="0.1" value="5" />
            <span class="ignore-unit">Chaos</span>
            <span class="ignore-count" id="ignoredCountHint"></span>
          </div>
          <div class="ignore-presets" id="ignorePresets">
            <button type="button" class="ignore-preset-btn" data-threshold="0">0 Chaos</button>
            <button type="button" class="ignore-preset-btn" data-threshold="1">1 Chaos</button>
            <button type="button" class="ignore-preset-btn" data-threshold="3">3 Chaos</button>
            <button type="button" class="ignore-preset-btn" data-threshold="5">5 Chaos</button>
          </div>
        </div>
      </div>
    </section>

    <aside>
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">Profit Summary &amp; Session</div>
        </div>
        <div class="verdict-banner profit" id="verdictBanner">
          <div>
            <div class="verdict-label">Total Profit / Hour</div>
            <div class="verdict-value" id="divPerHourVal">+0.0 Div/h</div>
            <div style="font-size:11px;color:var(--text-muted);margin-top:2px;font-variant-numeric:tabular-nums;" id="hourlyTotalCostLine"></div>
          </div>
          <div class="verdict-pill" id="verdictPill">Break-even</div>
        </div>

        <div class="entry-sidebar-box">
          <div class="entry-sidebar-head">
            <span class="entry-sidebar-title">Entry Fragments</span>
            <span class="entry-sidebar-total" id="entryTotalLine">0.00 Div</span>
          </div>
          <div class="entry-list" id="entryList"></div>
        </div>

        <div class="kpi-grid">
          <div class="kpi">
            <div class="kpi-label">Net EV / Kill</div>
            <div class="kpi-val" id="netProfitVal">+0.00 Div</div>
            <div class="kpi-sub" id="grossEvSub">Gross: 0.00 Div</div>
          </div>
          <div class="kpi">
            <div class="kpi-label">Entry Cost / Kill</div>
            <div class="kpi-val div-txt" id="entryCostPerKillVal">0.00 Div</div>
          </div>
          <div class="kpi">
            <label class="kpi-label" for="killTime">Time / Run</label>
            <div class="kpi-input-wrap">
              <input type="text" inputmode="numeric" pattern="[0-9]*" id="killTime" value="120" />
              <span class="kpi-unit">sec</span>
            </div>
          </div>
        </div>

        <div class="masters-stack">
          <button type="button" class="master-btn doryani" id="btnMasterDoryani" data-tooltip-id="master_doryani">
            <span class="master-status" id="statusDoryani">OFF</span>
            <div class="master-avatar" id="avatarDoryani"></div>
            <div class="master-info">
              <div class="master-top-line"><span class="master-name">Doryani</span></div>
              <div class="master-effect"><span class="master-boost">+25%</span><span class="master-sub">Extra Unique</span></div>
            </div>
          </button>
          <button type="button" class="master-btn jado" id="btnMasterJado" data-tooltip-id="master_jado">
            <span class="master-status" id="statusJado">OFF</span>
            <div class="master-avatar" id="avatarJado"></div>
            <div class="master-info">
              <div class="master-top-line"><span class="master-name">Jado</span></div>
              <div class="master-effect"><span class="master-boost">+85%</span><span class="master-sub">Lineage Supp.</span></div>
            </div>
          </button>
        </div>

        <div class="sim-divider"></div>

        <div class="sim-controls">
          <label for="simKills" style="font-size:11.5px;color:var(--text-muted);">Kills:</label>
          <input type="range" id="simRange" min="1" max="1000" step="1" value="100" />
          <input type="number" id="simKills" min="1" max="5000" value="100" />
          <span class="hint" style="font-size:10px;" id="simDurationHint">≈ 3.3 h</span>
        </div>
        <div class="sim-summary">
          <div><div class="s-lbl">Total Cost</div><div class="s-val" id="simCost">0 Div</div></div>
          <div><div class="s-lbl">Expected Loot</div><div class="s-val div-txt" id="simRev">0 Div</div></div>
          <div><div class="s-lbl">Net Profit (N)</div><div class="s-val" id="simNet">0 Div</div></div>
        </div>
        <div class="milestones-wrap">
          <div class="milestones-head">
            <div class="milestones-title">Profit &amp; Win Chance</div>
            <button type="button" class="formula-btn" id="btnToggleFormula" data-ui-title="Profit Chance Formula" data-ui-tip="Нажми, чтобы раскрыть точные формулы с расшифровками и живыми цифрами, или наведи на любую карточку забегов ниже.">? Formula</button>
          </div>
          <div class="formula-box" id="formulaBox"></div>
          <div class="milestones-grid" id="milestonesGrid"></div>
        </div>
      </div>
    </aside>
  </main>

  <div class="poe-tooltip" id="poeTooltip" aria-hidden="true"></div>
  <div class="toast" id="toast"></div>

  <script>
    const STORAGE_KEY = "poe2_boss_calc_v50_8bosses";
    const PREV_STORAGE_KEYS = [
      "poe2_boss_calc_v49_multiboss",
      "poe2_boss_calc_v48_multiboss",
      "poe2_boss_calc_v47_multiboss",
      "poe2_boss_calc_v46_multiboss"
    ];
    const LEGACY_STORAGE_KEY = "poe2_boss_calc_v45_fixed";
    const TRADE_BASE_URL = "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast";
    const PRICE_API_URL = "https://murov2112-wq.github.io/poe2-boss-calc/data/prices.json";
    const JADO_MULT = 1.85;

    function getWikiUrl(name) {
      return `https://www.poe2wiki.net/wiki/${encodeURIComponent(String(name || "").trim().replace(/\s+/g, "_")).replace(/'/g, "%27")}`;
    }

    const DEFAULT_SPLIT_VARIANTS = [
      { id: "sp_shadow", cls: "cls-shadow", label: "Shadow Starting Point", modStat: "Can Allocate Passive Skills from the Shadow's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXL4QpAMBQG0Hf5fkuRjPsqkoarbq1ZdhWtvbvw-3QSolo9IyhhDyq7ByHych52doxcfB5BQ4LegUGwfkWBTZzy8YOsIPAVnCyi5Rumuq66xvSma5HHPOYHqTUdGGgAAAA" },
      { id: "sp_ranger", cls: "cls-ranger", label: "Ranger Starting Point", modStat: "Can Allocate Passive Skills from the Ranger's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXL0QpAQBAF0H-5z1KIZX5F0mLU1MZmR9G2_y48n05EUKtnAEXsXmXfQAg8n4edHCNlnwdQH6G3ZxDstiDDKk75-EEWEPjyTmbR_A1jVRRN2bXG1EhDGtIDGC-v52gAAAA" },
      { id: "sp_warrior", cls: "cls-warrior", label: "Warrior Starting Point", modStat: "Can Allocate Passive Skills from the Warrior's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXL3QpAQBAG0Hf5rqX8bcyrSFqMmtrY7Cja9t2F69OJCGr1DKCI3avsGwiB5_Owk2Ok7PMA6iP09gyC3RZkWMUpHz_IAgJf3sksmr9hLKqma01Z1AZpSEN6AF4JxVRoAAAA" },
      { id: "sp_sorceress", cls: "cls-sorceress", label: "Sorceress Starting Point", modStat: "Can Allocate Passive Skills from the Sorceress's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXLSwqAMAwFwLu8tUjFD5iriEi1EQJFi42glN5d1PUwCVGtnhGUsAeVfQMh8nIedvaMXHweQUOC3oFBsJtDgVW88vGDOBD4Cl4W0fINU123fdN3xlTIYx7zAzcR6hpoAAAA" },
      { id: "sp_mercenary", cls: "cls-mercenary", label: "Mercenary Starting Point", modStat: "Can Allocate Passive Skills from the Mercenary's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXL0QpAMBQG4Hf5r5cLwpxXkTQcdWqx7Chae3fh-utLiOr0jKCEPajsGwiR5_Nwk2dk83kE9Ql6BwbBbQsMVvHKxw-ygMBX8DKLFm8Y28rWXdlYizzkIT9qVB8tZwAAAA" },
      { id: "sp_templar", cls: "cls-templar", label: "Templar Starting Point", modStat: "Can Allocate Passive Skills from the Templar's starting point", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACiXL4QpAMBQG0Hf5fktZEvdVJA1X3Vrbsqto7d2F36eTkdTqmUAZIaoED0Li9Tzs4hil-jyBxgy9I4Ng_YYKuzjl4wfZQOArOllF6zfMTdf3ZmgbY1CmMpUHf1_fS2gAAAA" }
    ];

    const DEFAULT_GLOVES_VARIANTS = [
      { id: "hf_raven", cls: "cls-raven", label: "Raven-Touched", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWPQQrCMBBFr1L-xk0QSqG0WQqKd5BSYpLWQNqESSpKyN0lglBn9Yf3ZuAnhCjiFsATnI_GreAIWm4k7lYjM6xi0eC4OiJHh1BdrJkfEQzx7Qs4rzOJp1bViYTUFMC-LwP4Lf0csSowTMbGIhRgFDj0y1sjTTyWg7Gp-65um67tkYc87PyExQQ57vZdlI5o81GrvwqTsEEjl_kAAllaFeMAAAA" }
    ];

    const DEFAULT_AUSPEX_VARIANTS = [
      { id: "au_raven", cls: "cls-raven", label: "Raven-Touched", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQuDMAyF_4rkLAMRRL3tsH8wdhkiXY0sULVrUugo_ve1jIHLKfney-NFYFHiGfoImxXaVuiBUXunHgZhL2FVCyZ2fWJx9mwxQAnytpldwssTk2BxQ5bEc1aKusefQ61TwjMZQfcVaEoYgzWkSU75Yayrrq2aum062Id9OPgjLMR6PNyHVW_OeSs4_XWfleHUO88HPNEAxtwAAAA" }
    ];

    const DEFAULT_CM_VARIANTS = [
      { id: "cm_massive", cls: "cls-cm-massive", label: "Massive Ring", modStat: "Only affects Passives in Massive Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjXMzwrCMAwG8FeRnIeH-Yexq159AhGpa8RA15QmA0e3dzdVJJDD70u-AqJOJ4G-ACcljtCD4DBl9wgIawPRjWh24qiZQ0C_uaC6kXN6sZBAAzqnenEm0-gNaqU1Xss_cl9-UlDMv4C8Mb5ToIF0Wx_uu-O-PbSd7aWD9WbzAfztLaKdAAAA" },
      { id: "cm_verylarge", cls: "cls-cm-verylarge", label: "Very Large Ring", modStat: "Only affects Passives in Very Large Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjXMzwrCMAwG8FeRnIeH-Zdd9eoTiIy4Rgx0TWkzcNS9u6kigRx-X_IVyIo6ZegKSFSWAB1kGqaEd0-wNBBwJLOTBE3iPbnVhRRHSfEpmTM0oHOsF2c2Dc6gVlrjtfwj_PKDvVL6BeyM6RU9D6zr-tBv9tt21x5tvw-w3Gw-FZ1lVJ0AAAA" },
      { id: "cm_large", cls: "cls-cm-large", label: "Large Ring", modStat: "Only affects Passives in Large Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjWMQQrCMBBFryJ_XVzEWiRb3XoCKRKbEQfSTEimUKm5u7Ti9r33_4KiTqcCu0CSskRYFBqm7B6BUBtENxIszhI1Swjkd1dSN0pOLylc0EDfaS0u7EaJHs12WWBvy1-5DT85KOWfYA8LmlPggXW_Du6HrjVHc-pa8-lQ-9rXL6GWEvKdAAAA" },
      { id: "cm_medlarge", cls: "cls-cm-medlarge", label: "Medium-Large Ring", modStat: "Only affects Passives in Medium-Large Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjXMwQrCMAwG4FeRnIeH6UR21atPICLdGjHQNaXJQOn27qaKBHL4_uQvIOp0FugLcFLiCD0IjnN2Q0BYG4huQrMTR80cAvrNBdVNnNOThQQa0HeqF2cyjd6gVlrjtfwj9-UHBcX8C8gb4ysFGkm39eG-O-zbrj3aXjpYbzYfPIz6w50AAAA" },
      { id: "cm_medium", cls: "cls-cm-medium", label: "Medium Ring", modStat: "Only affects Passives in Medium Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjXMwQrCMAwG4FeRnIeHOUV21atPICJ1jRjomtJk4Oj27qaKBHL4_uQvIOp0EugLcFLiCD0IDlN2j4CwNhDdiGYnjpo5BPSbC6obOacXCwk0oHOqF2cyjd6gVlrjtfwj9-UnBcX8C8gb4zsFGki39eG-O3Ttvj3aXjpYbzYfiIeNZZ0AAAA" },
      { id: "cm_small", cls: "cls-cm-small", label: "Small Ring", modStat: "Only affects Passives in Small Ring", tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACjXMTQoCMQwF4KtI1oOL-oPMVreeQAaJ04iBTlPaDCh17m6qSCCL7yWvQlHUuUBfQZKyROih0DhnvAWCpYOIE5kdJWqWEMivzqQ4SU4PKVygA32ldnFi0-gNWqU1Xuo_wi_fOSjlX8DemJ4p8Mi6bg_XzX7rdu5g--1gGWw-srJdBp0AAAA" }
    ];

    const ATLAS_MASTERS = {
      master_doryani: {
        id: "master_doryani", rarity: "unique",
        imgUrl: "https://cdn.poe2db.tw/image/Art/2DArt/UIImages/InGame/AtlasScreen/AtlasIconContent/AtlasIconContentCorruption.webp",
        name: "Head of the Snake", base: "Doryani's Science", itemClass: "Atlas Master — Tier 4",
        stats: [
          "Pinnacle Bosses have 25% chance to drop an additional Unique item",
          "Players may not Revive during Pinnacle Boss Encounters",
          "Powerful Map Bosses have 5% chance when defeated to reveal a nearby Citadel"
        ]
      },
      master_jado: {
        id: "master_jado", rarity: "gem",
        imgUrl: "https://cdn.poe2db.tw/image/Art/2DArt/UIImages/InGame/AtlasScreen/AtlasIconContent/AtlasIconContentNamelessSeer.webp",
        name: "Untold Histories", base: "Jado's Spycraft", itemClass: "Atlas Master — Tier 4",
        stats: [
          "35% increased chance to find Lineage Supports",
          "Pinnacle Bosses take 35% less Damage",
          "Pinnacle Bosses have 50% increased chance to drop Lineage Supports"
        ]
      }
    };

    const RICH_ITEMS = {
      // 1. Raven
      ef_tang_1: { itemClass: "Map Fragments", props: ["Stack Size: 1 / 10"], implicit: "Bring this to the Mirror in the Withered Willow.", flavour: "Witness the genesis of madness." },
      r6: { base: "Ruby", itemClass: "Jewel", props: ["Limited to: 1"], stats: ["Can Allocate Passive Skills from the Shadow / Ranger / Warrior / Sorceress / Mercenary / Templar starting point", "Corrupted"], flavour: "\"Try on another life. See how it fits. You'll find that your one life is utterly inadequate.\" — He of Many Names and Many Faces" },
      r4: { base: "Engraved Bracers", itemClass: "Gloves", props: ["Evasion Rating: (417-555)", "Runic Ward: 30"], req: "Level 65, Dex 76", implicit: "Grants Skill: Level (18-20) Crushing Fear", stats: ["(200-299)% increased Evasion Rating", "(7-17)% increased Attack Speed", "+(13-23) to Dexterity", "Adds (19-23) to (31-37) Chaos Damage to Attacks", "Gain 1 Fear Incarnate when you Cull a target", "[ Raven-Touched ]"], flavour: "If fear doesn't kill you, I will." },
      r3: { base: "Exquisite Vest", itemClass: "Body Armour", props: ["Evasion Rating: (1581-1734)", "Base Movement Speed: -0.03"], req: "Level 61, 226 Dex", implicit: "Grants Skill: Level 14 Mist Raven", stats: ["Ignore all Movement Penalties from Armour", "(210-240)% increased Evasion Rating", "+(70-120) to maximum Life", "100% increased Attribute Requirements", "Chance to Deflect is Lucky while on Low Life", "Enemies in your Presence gain 1 Gruelling Madness each second", "[ Raven-Touched ]"], flavour: "\"The boy is a bad omen,\" he cried. \"Ravens gather before him!\" That night, a new raven appeared, and shadowed the Auspex for the rest of his days." },
      r5: { base: "Perching Staff", itemClass: "Staff", props: [], req: "Level 65, 114 Int", implicit: "Grants Skill: Spiralling Conspiracy", stats: ["(8-16)% increased Cast Speed", "+(20-30) to Intelligence", "Minions deal (80-120)% increased Damage", "Minions have (10-20)% chance to inflict Gruelling Madness on Hit", "(30-50)% increased Spirit Reservation Efficiency of Skills"], flavour: "\"Where the boy went, ravens gathered, feasting on misery. His vile influence spread, swift as the carnage they wrought.\"" },
      r1: { base: "Amethyst Ring", itemClass: "Ring", props: [], req: "Level 20", implicit: "+(7-13)% to Chaos Resistance", stats: ["+(60-100) to maximum Mana", "+(15-25) to Intelligence", "Curses you inflict can affect Hexproof Enemies", "Curses you inflict spread to enemies within 3 metres when Cursed enemy dies", "Gain 1 Dark Whisper every second there is a Cursed Enemy in your Presence", "(20-40)% increased Damage with Hits against targets in your Presence"], flavour: "The tribe revelled wildly, unaware that each fruit they ate further bound their continuity to the fog's. In time, the merest touch could break their reality." },
      r2: { base: "Flanged Mace", itemClass: "One Hand Mace", props: ["Physical Damage: (196-230) to (294-346)", "Critical Hit Chance: (10-13)%", "Attacks per Second: (1.65-1.77)", "Weapon Range: 1.3"], req: "Level 67, 134 Str", implicit: "Grants Skill: Level 16 Harbinger of Madness", stats: ["(240-300)% increased Physical Damage", "+(5-8)% to Critical Hit Chance", "(14-22)% increased Attack Speed", "Hits with this Weapon inflict (2-5) Gruelling Madness", "Enemies in your Presence have additional Power equal to their Gruelling Madness"], flavour: "\"You mortals are insidious. You repress your evil, or deny it exists. Liars! When I open your heads, that violence floods out.\"" },
      r9: { base: "Congealed Mist", itemClass: "Augment", props: ["Stack Size: 1 / 10", "Limited to: 1"], req: "Level 60", implicit: "Socket-bound", stats: ["Helmets: Raven-Touched", "Place into an empty Augment Socket in a Helmet to apply its effect to that item. Once socketed it cannot be retrieved or replaced."], flavour: "It reached out a long, horrific limb, and touched it to my forehead. Awareness grew there. The truth. A window into limitless darkness... and loneliness." },
      r8: { base: "Lineage Support", itemClass: "Support — Lineage, Spell, Trigger, AoE, Duration", props: ["Category: Spell Echo"], req: "Level 65", implicit: "Supports non-instant Spells you cast yourself. Supported Spells will Trigger Fragment Self, creating a Fractured Mimic.", stats: ["Supported Spells Trigger Fragment Self", "Supported Spells deal 50% less Damage when cast by Fractured Mimics", "Fractured Mimics are created within 1.5 metres", "Fractured Mimic duration is 5 seconds", "Limit 4 Fractured Mimics"], flavour: "Upon his return, their fear was his weapon." },
      r7: { base: "Lineage Support", itemClass: "Support — Lineage, Minion, Persistent", props: ["Category: Hulking Minions", "Additional Reservation: 30 Spirit"], req: "Level 65", implicit: "Supports Skills which summon Companions, causing them to be Gigantic and gain Evasion and Deflection based on your own.", stats: ["Companions from Supported Skills are Gigantic", "Companions from Supported Skills have +4 to Evasion Rating per 10 Evasion Rating you have", "Companions from Supported Skills have +4 to Deflection Rating per 10 Deflection Rating you have"], flavour: "In his roiling fog, their fear becomes form. Dark truths unveiled by a shroud. They see only their perception of him, and thus, he is remade." },

      // 2. The Arbiter of Ash
      ef_arb_1: { itemClass: "Pinnacle Keys", props: ["Used in: The Burning Monolith"], implicit: "Can be placed in a door in The Burning Monolith.", flavour: "A carved piece of something older than the Vaal." },
      ef_arb_2: { itemClass: "Pinnacle Keys", props: ["Used in: The Burning Monolith"], implicit: "Can be placed in a door in The Burning Monolith.", flavour: "The carvings it holds are too worn to decipher." },
      ef_arb_3: { itemClass: "Pinnacle Keys", props: ["Used in: The Burning Monolith"], implicit: "Can be placed in a door in The Burning Monolith.", flavour: "Pictographs seem to convey a dire warning." },
      a1: { base: "Diamond", itemClass: "Jewel", props: ["Limited to: 1"], stats: ["+(1-3) to Level of all <Random Skill> Skills", "Corrupted"], flavour: "Even entropy cannot erode absolute conviction." },
      a2: { base: "Grand Regalia", itemClass: "Body Armour", props: ["Base Movement Speed: -0.04", "Has 4 Augment Sockets"], req: "Level 65, 41 Str, 41 Dex, 41 Int", stats: ["(300-400)% increased Armour, Evasion and Energy Shield", "3 Random Socket Modifiers per Socket filled (Attributes / Spirit / Elemental Res / Chaos Res / Life / Mana / Global Defences / Regen / Crit Red. / Stun Threshold)"] },
      a3: { base: "Shrine Sceptre", itemClass: "Sceptre", props: [], req: "Level 55, 17 Str, 38 Int", implicit: "Grants Skill: Purity of Fire", stats: ["50% reduced Spirit", "Gain (40-60)% of Damage as Extra Fire Damage", "Allies in your Presence Regenerate (2-3)% of their Maximum Life per second", "Allies in your Presence Gain (20-30)% of Damage as Extra Fire Damage", "Enemies in your Presence Resist Elemental Damage based on their Lowest Resistance"], flavour: "Fire destroys, yet fire also purifies. Always, life is born anew." },
      a4: { base: "Grand Visage", itemClass: "Helmet", props: [], req: "Level 65, 36 Str, 36 Dex, 36 Int", stats: ["(150-200)% increased Armour, Evasion and Energy Shield", "+(60-100) to maximum Mana", "25% increased Light Radius", "Equipment and Skill Gems have 25% increased Attribute Requirements", "You can Socket 2 additional copies of each Lineage Support Gem, in different Skills"] },
      a5: { base: "Grand Cuisses", itemClass: "Boots", props: [], req: "Level 65, 34 Str, 34 Dex, 34 Int", stats: ["30% increased Movement Speed", "(200-250)% increased Armour, Evasion and Energy Shield", "Dodge Roll avoids all Hits", "Gain Overencumbrance for 4 seconds when you Dodge Roll", "Your speed is unaffected by Slows while Sprinting"] },
      a6: { base: "Grand Manchettes", itemClass: "Gloves", props: [], req: "Level 65, 32 Str, 32 Dex, 32 Int", stats: ["(10-15)% increased Skill Speed", "(150-200)% increased Armour, Evasion and Energy Shield", "Immobilise enemies at 50% buildup instead of 100%", "(30-50)% increased Damage against Immobilised Enemies"] },
      a7: { base: "Lineage Support", itemClass: "Support — Lineage, Spell, Fire", props: ["Affected by Jado (+85%)"], req: "Level 52", implicit: "Supports Fire Spells, causing you to gain Elemental Archon when Igniting with them.", stats: ["100% chance to gain Elemental Archon on Igniting an Enemy with Supported Skills"] },
      a8: { itemClass: "Vault Keys", props: ["Single-use Vault Key"], implicit: "Open a Reliquary portal by using this item at The Reliquary Vault.", stats: ["Can only be used once"], flavour: "They knew the truth, but had no choice. Generations hence, perhaps, one day, there would be a chance." },

      // 3. The Arbiter of Divinity
      ef_div_1: { itemClass: "Pinnacle Keys", props: ["Used in: The Origin Tower"], implicit: "Opens a portal to The Arbiter of Divinity in The Origin Tower." },
      d1: { base: "Ancient Mail", itemClass: "Body Armour", stats: ["Exclusive drop from The Arbiter of Divinity (30.0% pool weight)"] },
      d2: { base: "Ancient Visor", itemClass: "Helmet", stats: ["Exclusive drop from The Arbiter of Divinity (26.4% pool weight)"] },
      d3: { base: "Ancient Leggings", itemClass: "Boots", stats: ["Exclusive drop from The Arbiter of Divinity (17.3% pool weight)"] },
      d4: { base: "Ultimate Life Flask", itemClass: "Life Flask", stats: ["Exclusive drop from The Arbiter of Divinity (17.3% pool weight)"] },
      d5: { base: "Grand Spear", itemClass: "Spear", stats: ["Exclusive drop from The Arbiter of Divinity (6.0% pool weight)"] },
      d6: { base: "Solar Amulet", itemClass: "Amulet", stats: ["Exclusive chase drop from The Arbiter of Divinity (3.0% pool weight)"] },
      d7: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Lineage Support from The Arbiter of Divinity"] },
      d8: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Lineage Support from The Arbiter of Divinity"] },
      d9: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Lineage Support from The Arbiter of Divinity"] },
      d10: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Lineage Support from The Arbiter of Divinity"] },

      // 4. Xesht, We That Are One
      ef_xes_1: { itemClass: "Pinnacle Keys", props: ["Used in: Monastery of the Keepers"], implicit: "Use at the Realmgate to challenge Xesht, We That Are One." },
      x1: { base: "Diamond", itemClass: "Jewel", props: ["Limited to: 1"], stats: ["Only affects Passives in (Small / Medium / Medium-Large / Large / Very Large / Massive) Ring", "Passives in Radius can be Allocated without being connected to your tree", "Corrupted"] },
      x2: { base: "Spiral Wraps", itemClass: "Gloves", stats: ["Adds Lightning Damage to Attacks per Intelligence", "Increased Attack Speed per Dexterity"] },
      x3: { base: "Lapis Amulet", itemClass: "Amulet", stats: ["Damage Penetrates Cold Resistance against Chilled Enemies", "Blinds Chilled Enemies on Hit"] },
      x4: { base: "Amber Amulet", itemClass: "Amulet", stats: ["Increased Maximum Life", "Increased Fire Resistance", "Enemies in your Presence are Covered in Ash"] },
      x5: { base: "Jade Amulet", itemClass: "Amulet", stats: ["Triggers Greater Lightning Bolt on Critical Hit", "Ignore Lightning Resistance of Enemies on Critical Hit"] },
      x6: { base: "Garment", itemClass: "Body Armour", stats: ["+1 to Level of all Elemental Skill Gems", "Increased Global Defences", "Corrupted"] },
      x7: { base: "Visceral Quiver", itemClass: "Quiver", stats: ["Chaos Damage & Critical Hit bonuses for Bow Attacks"] },
      x8: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Breach Lineage Support from Xesht"] },
      x9: { itemClass: "Vault Keys", props: ["Single-use Vault Key"], implicit: "Open a Reliquary portal by using this item at The Reliquary Vault.", stats: ["Can only be used once"] },

      // 5. The Bodach
      ef_bod_1: { itemClass: "Pinnacle Keys", props: ["Requires 5× per boss encounter", "Used in: Caer Tarth"], implicit: "Combine 5× Call of the Shadows to challenge The Bodach." },
      b1: { base: "Stoic Sceptre", itemClass: "Sceptre", stats: ["Exclusive drop from The Bodach"] },
      b2: { base: "Heartwood Shortbow", itemClass: "Bow", stats: ["Exclusive drop from The Bodach"] },
      b3: { base: "Primal Markings", itemClass: "Body Armour", stats: ["Exclusive drop from The Bodach"] },
      b4: { base: "Twisted Wand", itemClass: "Wand", stats: ["Exclusive drop from The Bodach"] },
      b5: { base: "Tenebrous Crown", itemClass: "Helmet", stats: ["Exclusive drop from The Bodach"] },
      b6: { itemClass: "Idol", props: ["Currency Exchange"], stats: ["Rare Ritual Idol dropped by The Bodach"] },
      b7: { itemClass: "Idol", props: ["Currency Exchange"], stats: ["Ritual Idol dropped by The Bodach"] },
      b8: { itemClass: "Idol", props: ["Currency Exchange"], stats: ["Ritual Idol dropped by The Bodach"] },
      b9: { itemClass: "Idol", props: ["Currency Exchange"], stats: ["Ritual Idol dropped by The Bodach"] },
      b10: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Ritual Lineage Support from The Bodach"] },
      b11: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Ritual Lineage Support from The Bodach"] },
      b12: { itemClass: "Vault Keys", props: ["Single-use Vault Key"], implicit: "Open a Reliquary portal by using this item at The Reliquary Vault.", stats: ["Can only be used once"] },

      // 6. The Aberration
      ef_abe_1: { itemClass: "Pinnacle Keys", props: ["Used in: Verisium Crater"], implicit: "Opens a portal to The Aberration in Verisium Crater." },
      ab1: { base: "Aberrant Sledge", itemClass: "Two Hand Mace", stats: ["Exclusive drop from The Aberration"] },
      ab2: { base: "Venerable Defender", itemClass: "Shield", stats: ["Exclusive drop from The Aberration"] },
      ab3: { base: "Revered Vestments", itemClass: "Body Armour", stats: ["Exclusive drop from The Aberration"] },
      ab4: { itemClass: "Expedition Ore", props: ["Guaranteed 1-of-3 Ore drop (Not boosted by Doryani)"], stats: ["Dropped by The Aberration"] },
      ab5: { itemClass: "Expedition Ore", props: ["Guaranteed 1-of-3 Ore drop (Not boosted by Doryani)"], stats: ["Dropped by The Aberration"] },
      ab6: { itemClass: "Expedition Ore", props: ["Guaranteed 1-of-3 Ore drop (Not boosted by Doryani)"], stats: ["Dropped by The Aberration"] },
      ab7: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Expedition Lineage Support from The Aberration"] },
      ab8: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Expedition Lineage Support from The Aberration"] },
      ab9: { itemClass: "Ancient Augment Rune", props: ["Currency Exchange"], stats: ["Rare Augment Rune dropped by The Aberration"] },
      ab10: { itemClass: "Ancient Augment Rune", props: ["Currency Exchange"], stats: ["Rare Augment Rune dropped by The Aberration"] },
      ab11: { itemClass: "Ancient Augment Rune", props: ["Currency Exchange"], stats: ["Rare Augment Rune dropped by The Aberration"] },
      ab12: { itemClass: "Ancient Augment Rune", props: ["Currency Exchange"], stats: ["Rare Augment Rune dropped by The Aberration"] },

      // 7. Vessel of Kulemak (Empowered)
      ef_kul_1: { itemClass: "Pinnacle Keys", props: ["Used in: The Black Cathedral"], implicit: "Opens a portal to Vessel of Kulemak (Empowered)." },
      k1: { base: "Timeless Jewel", itemClass: "Jewel", props: ["Limited to: 1"], stats: ["Conquers Passives in Radius with Abyssal Tribute", "Corrupted"] },
      k2: { base: "Tethering Bands", itemClass: "Gloves", stats: ["Rare exclusive drop from Vessel of Kulemak (Empowered)"] },
      k3: { base: "Desecrated Staff", itemClass: "Staff", stats: ["Exclusive drop from Vessel of Kulemak"] },
      k4: { base: "Fine Belt", itemClass: "Belt", stats: ["Has 2 Abyssal / Rune Sockets", "Increased effect of Socketed Jewels"] },
      k5: { itemClass: "Abyssal Bone", props: ["Guaranteed 1-of-3 Ancient Bone (Not boosted by Doryani)"], stats: ["Desecration crafting currency from Empowered Kulemak"] },
      k6: { itemClass: "Abyssal Bone", props: ["Guaranteed 1-of-3 Ancient Bone (Not boosted by Doryani)"], stats: ["Desecration crafting currency from Empowered Kulemak"] },
      k7: { itemClass: "Abyssal Bone", props: ["Guaranteed 1-of-3 Ancient Bone (Not boosted by Doryani)"], stats: ["Desecration crafting currency from Empowered Kulemak"] },
      k8: { base: "Abyssal Signet", itemClass: "Ring", props: ["Guaranteed drop every kill (Not boosted by Doryani)"], stats: ["Exclusive ring dropped by Vessel of Kulemak"] },
      k9: { base: "Lineage Support", itemClass: "Support — Lineage", props: ["Affected by Jado (+85%)"], stats: ["Exclusive Abyss Lineage Support from Vessel of Kulemak"] },

      // 8. Sevira, Sovereign of Silas
      ef_sev_1: { itemClass: "Pinnacle Keys", props: ["Used in: The Sanguar Sanctuary"], implicit: "First of three Signets required to challenge Sevira." },
      ef_sev_2: { itemClass: "Pinnacle Keys", props: ["Used in: The Sanguar Sanctuary"], implicit: "Second of three Signets required to challenge Sevira." },
      ef_sev_3: { itemClass: "Pinnacle Keys", props: ["Used in: The Sanguar Sanctuary"], implicit: "Third of three Signets required to challenge Sevira." },
      s1: { base: "Diamond", itemClass: "Jewel", props: ["Limited to: 1"], stats: ["Exclusive chase jewel from Sevira, Sovereign of Silas", "Corrupted"] },
      s2: { base: "Scarlet Pendant", itemClass: "Amulet", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s3: { base: "Winged Dagger", itemClass: "Dagger", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s4: { base: "Loaded Belt", itemClass: "Belt", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s5: { base: "Anemic Flask", itemClass: "Life Flask", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s6: { base: "Conscripted Instrument", itemClass: "Sceptre", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s7: { base: "Covetous Blade", itemClass: "Sword", stats: ["Exclusive drop from Sevira, Sovereign of Silas"] },
      s8: { itemClass: "Sanguar Vault Currency", props: ["Guaranteed vault reward (Not boosted by Doryani)"], stats: ["Obtained from Sevira's Sanguar Vault alongside Forgemark choice"] }
    };

    const BOSS_DEFS = {
      tangmazu: {
        id: "tangmazu",
        shortName: "Raven",
        tabTag: "Delirium",
        title: "The Raven Trickster",
        subtitle: "Delirium Pinnacle · Withered Willow",
        iconId: "ef_tang_1",
        iconUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Maps/TangamazuKey.webp",
        killTimeSec: 120,
        simKills: 100,
        entries: [
          {
            id: "ef_tang_1", qty: 1, rarity: "currency",
            imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Maps/TangamazuKey.webp",
            name: "Raven's Reflection",
            wikiUrl: getWikiUrl("Raven's Reflection"),
            ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/ravens-reflection",
            priceChaos: 3.3 * 27.6, curr: "div"
          }
        ],
        items: [
          { id: "r6", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Jewels/Uniques/SplitPersonality.webp", name: "Split Personality", nameNote: "(Unid)", wikiUrl: getWikiUrl("Split Personality"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQoDIRRDr1Ky9gSeorTLMhRn_MIHR8X_XQzi3YuLAZtVXgIhHaJOm8B25KKcEyyEjlbdHgnDILmTYPEukfXxpCo5uch6wUCvMqtX2yfNIYH99Dt3ycMgcFSqs9jGtmDHyXJ8F14se0rKgcn_HQsuCmFM_QDCSGwHuQAAAA", priceChaos: 11 * 27.6, curr: "div", chance: 3.0, manualState: null, variantsOpen: true, variants: DEFAULT_SPLIT_VARIANTS },
          { id: "r4", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/Gloves/Uniques/ChokingMists.webp", name: "Horror's Flight", nameNote: "(Unid)", wikiUrl: getWikiUrl("Horror's Flight"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOwQrCMBBEf6XMxUu-IEdB8R9Kkdhs60KalN2tIKH_LhGEOqcZ5jFMhVqwTeErympcMjyUxk3CIxF2hxwWgsetiBQ5aXdNPD8NDvZeW3HJs4QXxe4sYSRRuO-kwvf1x4Qc4TBxsgb4ftiHQ6xYWMf7IR8sR8rGE1P8uziFpIS96QPr3isFwwAAAA", priceChaos: 17, curr: "chaos", chance: 10.0, manualState: null, variantsOpen: true, variants: DEFAULT_GLOVES_VARIANTS },
          { id: "r3", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/BodyArmours/Uniques/The%20Auspex.webp", name: "The Auspex", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Auspex"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk69A_KF1CKGosU4HjuJEMKSb_HnkoODfpno7jCoiiZoGhwJqU1wgDCM15w3cgOHqIuJCxx4e6W5ZEO_Sgv1TZff9mFlbqniRqvHZZ1Vj-CYzOsOegtNXHdEyNLbCwzK_GNyc7isqeyV22eQxiu6pOxVBpobwAAAA", priceChaos: 0.2, curr: "chaos", chance: 17.0, manualState: null, variantsOpen: true, variants: DEFAULT_AUSPEX_VARIANTS },
          { id: "r5", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Weapons/TwoHandWeapons/Staves/Uniques/RoostOfTheRavenKing.webp", name: "The Raven's Flock", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Raven's Flock"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOwQoCMQxEf6Xk4mW_YD_As6g3WSS2qRvstkuTFaTsv9sehJrTzJswTAFR1E1gLJBW5RRhBCG7ZXwEgn2AiAtVdp3JnPFN8SDmGJJ9wQD6WVt0omxnjk9zUfS-8lZZG2_l94HRVew5KOUWTPvU2QILi713vpPsKCp7Jvc30WOQOq_dF7n3cKXDAAAA", priceChaos: 2, curr: "chaos", chance: 5.0, manualState: null },
          { id: "r1", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Rings/Uniques/Veilpiercer.webp", name: "Veilpiercer", nameNote: "(Unid)", wikiUrl: getWikiUrl("Veilpiercer"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEf6Vozhdk6y906FJCUG25EdiOsZQhmPx75aHg3qR7Oo5rIIp6CMwN9qK8Z5hByB0V35HgmiBjImNP4liYqqMKE-hZOrwn0u0UvT04fwz3Lqt6tV8AszccOCrV_liuZbANEotbBz-c7CkrByb_ty1gFNvV9QWINJ-2vAAAAA", priceChaos: 0.2, curr: "chaos", chance: 35.0, manualState: null },
          { id: "r2", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Weapons/OneHandWeapons/OneHandMaces/Uniques/Murkmaw.webp", name: "Sadist's Mercy", nameNote: "(Unid)", wikiUrl: getWikiUrl("Sadist's Mercy"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVo6ZIvyAd0y9SxhKLachE4SrCUIZj8e-Wh4N509w6Oq6CGdihMFbbdeBOYQCkcBd-Z4BpBcCVnD4ysdtNhphJOGMHOvfF7RvlQHGYM5LSt-diz_nqU6DhxNiqtWK6lixVW1vDqcmc5khgnpvj3LmFWf9b0BZ_97TO-AAAA", priceChaos: 0.3, curr: "chaos", chance: 30.0, manualState: null },
          { id: "r9", group: "extra", rarity: "currency", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Currency/Delirium/DeliriumEndgameSocketable.webp", name: "Raven-Touched Shard", wikiUrl: getWikiUrl("Raven-Touched Shard"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/soul-cores/raven-touched-shard", priceChaos: 155 * 27.6, curr: "div", chance: 2.5, manualState: null },
          { id: "r8", group: "extra", rarity: "gem", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Gems/New/NewSupport/Lineage/TrickstersShard.webp", name: "Trickster's Shard", wikiUrl: getWikiUrl("Trickster's Shard"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/tricksters-shard", priceChaos: 5.5, curr: "chaos", chance: 4.3, manualState: null },
          { id: "r7", group: "extra", rarity: "gem", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Gems/New/NewSupport/Lineage/TangmazusThurible.webp", name: "Tangmazu's Thurible", wikiUrl: getWikiUrl("Tangmazu's Thurible"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/tangmazus-thurible", priceChaos: 3, curr: "chaos", chance: 3.5, manualState: null }
        ]
      },
      arbiter: {
        id: "arbiter",
        shortName: "Arbiter of Ash",
        tabTag: "Uber · 3 Keys",
        title: "The Arbiter of Ash",
        subtitle: "Burning Monolith · Uber (3 Crisis Fragments)",
        iconId: "ef_arb_1",
        iconUrl: "https://cdn.poe2db.tw/image/Art/2DItems/QuestItems/PinnacleKey1.webp",
        killTimeSec: 150,
        simKills: 100,
        entries: [
          { id: "ef_arb_1", qty: 1, rarity: "currency", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/QuestItems/PinnacleKey1.webp", name: "Ancient Crisis Fragment", wikiUrl: getWikiUrl("Ancient Crisis Fragment"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/ancient-crisis-fragment", priceChaos: 2.3 * 27.6, curr: "div" },
          { id: "ef_arb_2", qty: 1, rarity: "currency", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/QuestItems/PinnacleKey2.webp", name: "Faded Crisis Fragment", wikiUrl: getWikiUrl("Faded Crisis Fragment"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/faded-crisis-fragment", priceChaos: 2.2 * 27.6, curr: "div" },
          { id: "ef_arb_3", qty: 1, rarity: "currency", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/QuestItems/PinnacleKey3.webp", name: "Weathered Crisis Fragment", wikiUrl: getWikiUrl("Weathered Crisis Fragment"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/weathered-crisis-fragment", priceChaos: 2.2 * 27.6, curr: "div" }
        ],
        items: [
          { id: "a1", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Jewels/Uniques/PrismOfBelief.webp", name: "Prism of Belief", nameNote: "(Unid)", wikiUrl: getWikiUrl("Prism of Belief"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACnWPvQrDMAyEXyXc7LFD8Vj6AN1LKG4sg8A_wXIKxfjdg1MK7lAtp9N3HKhCiimbQFektXCK0BBatmyentAUogkEjVtmCVNy04U8k4NCea8dXNmEFC3U0STQ9_pF5jg79oVyB3ObB_uJPQY_rOxfvmvgCH0-tdYUAsvyL24pFnZM9ucRZ7wQWp8dcmJqzOkAAAA", priceChaos: 15.6 * 27.6, curr: "div", chance: 15.0, manualState: null },
          { id: "a2", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/BodyArmours/Uniques/MoriorInvictus_M.webp", name: "Morior Invictus", nameNote: "(Unid)", wikiUrl: getWikiUrl("Morior Invictus"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACnWPwQrCMBBEf6XMOUcPkh8QD168SpG12cpCuilJWigh_y5RhHpwLjvDPBamIGXKS4ItCHOWoLBIPCyRHp5RDZQmhsUlRAmxO-sqQ-MN8ja34hRJXXflJ3khmPe_BHsrX4DUwWAUnzm2oq_9Ln6w-y7vrPjVtzuJwh4PtVaDSdLwD3esWUZh9zNnJJ8YtekFFS7JSu8AAAA", priceChaos: 10.2 * 27.6, curr: "div", chance: 41.0, manualState: null },
          { id: "a3", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Weapons/OneHandWeapons/Scepters/Uniques/SacredFlame.webp", name: "Sacred Flame", nameNote: "(Unid)", wikiUrl: getWikiUrl("Sacred Flame"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOwQnDMAxFVwk6Z4IM0AVyLKGotkwFjmIs5VBMdq9VKLg66T2Jz2-ghnYqLA2OYnwILKAUzorPTHDNILhTdyuGSnG6ZccZ7F2-9lVZaFoDFavuPa2H3dvvAyV2nTgbVT9s1zZgg501PAYeVo4kxokp_rVLmLU38_kArKysWb4AAAA", priceChaos: 5, curr: "chaos", chance: 7.0, manualState: null },
          { id: "a4", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/Helmets/Uniques/SolusIpse.webp", name: "Solus Ipse", nameNote: "(Unid)", wikiUrl: getWikiUrl("Solus Ipse"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFrxI05wS5QOlc6FJCUWO5CBzbWPJQjO9eeSi4mvTfg89vIIpaBbYGKSunCBsIHbXgKxD0FSKeZOyWQpXlmoVgBf3kwS4Fo1vuLPgedDRZ0aP9vFnDnoNSGWLv-xQbnCzHc8rTy46ismdyf8s8BhvQx30B0A9AE7oAAAA", priceChaos: 0.4, curr: "chaos", chance: 23.0, manualState: null },
          { id: "a5", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/Boots/Uniques/AbAeterno.webp", name: "Ab Aeterno", nameNote: "(Unid)", wikiUrl: getWikiUrl("Ab Aeterno"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFrxI05wTZQoceooSixDIIHDlY8lBM7l55KLia9N-XPr-BGlpVWBrkyzgLLKB01IJ7IrhnEDzJ2bpPKxkVyTCDfa7OngUlTI_KqqSOe5QnvdrvwG3HkZM_dmO7t0E2OFmP96CHlQOJcWQKf9UiJvVafb7-ymj2uwAAAA", priceChaos: 1, curr: "chaos", chance: 8.0, manualState: null },
          { id: "a6", group: "unique", rarity: "unique", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Armours/Gloves/Uniques/SineAequo.webp", name: "Sine Aequo", nameNote: "(Unid)", wikiUrl: getWikiUrl("Sine Aequo"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk69SpU8cSimvLVODIqSUPxeTfIw8FV5Pu3XFcA1GnVWBpkHelzLCAoK_FvRLCMQO7DY3diXG64KdmmEG_e2fX4jhMN8f-jaoo5vQ2K3u0X8YShiMlxdKN9VgH2WAj8c9BDy8FZKVIGP7WRZfElvU7AZVssDe-AAAA", priceChaos: 2 * 27.6, curr: "div", chance: 6.0, manualState: null },
          { id: "a8", group: "extra", rarity: "currency", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Maps/TwilightOrderReliquaryKeyPinnacle.webp", name: "The Arbiter's Reliquary Key", wikiUrl: getWikiUrl("The Arbiter's Reliquary Key"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/the-arbiters-reliquary-key", priceChaos: 11.4 * 27.6, curr: "div", chance: 0.5, manualState: null },
          { id: "a7", group: "extra", rarity: "gem", imgUrl: "https://cdn.poe2db.tw/image/Art/2DItems/Gems/New/NewSupport/Lineage/LineageArbiter.webp", name: "Arbiter's Ignition", wikiUrl: getWikiUrl("Arbiter's Ignition"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/arbiters-ignition", priceChaos: 8.2, curr: "chaos", chance: 6.0, manualState: null }
        ]
      },
      divinity: {
        id: "divinity",
        shortName: "Arbiter of Divinity",
        tabTag: "Origin Tower",
        title: "The Arbiter of Divinity",
        subtitle: "The Origin Tower · Pinnacle",
        iconId: "ef_div_1",
        iconUrl: "",
        killTimeSec: 150,
        simKills: 100,
        entries: [
          { id: "ef_div_1", qty: 1, rarity: "currency", imgUrl: "", name: "Origin Core", wikiUrl: getWikiUrl("Origin Core"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/origin-core", priceChaos: 2.0 * 27.6, curr: "div" }
        ],
        items: [
          { id: "d6", group: "unique", rarity: "unique", imgUrl: "", name: "Immaculate Adherence", nameNote: "(Unid)", wikiUrl: getWikiUrl("Immaculate Adherence"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFrxI05wTZMnbuWEJRbZkKZDtY8lBM7l57KLia9N-Dz2-ghlYVtgb5NM4JNlByteBLCK4VEkbq7BYjuipotOz-TYWSI1jBPuew9yxYlj1WIet0dPbKR_t5TL7jwGJUhjiuY4oNIqt7Tnl62VMyDkz-b2NA0b5v3Bfiq67pxAAAAA", priceChaos: 15 * 27.6, curr: "div", chance: 3.0, manualState: null },
          { id: "d5", group: "unique", rarity: "unique", imgUrl: "", name: "The Ordained", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Ordained"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACk2OsQrDMAxEfyVozhfkBzJ2aLcSghrLVOA4RlKGYvLvkYeCNd29g9NVUEM7FaYKRzE-MkygtJ2Cn0RwjZBxJ2evLw0PCciZAoxgv9LoLJjD8CyE4rBVedO7_mMPHUdORtKC5Vo6W2Fn3dbOd5IDZePI_q2fFjGpz2p3AxjN8S67AAAA", priceChaos: 3 * 27.6, curr: "div", chance: 6.0, manualState: null },
          { id: "d1", group: "unique", rarity: "unique", imgUrl: "", name: "Decree of Loyalty", nameNote: "(Unid)", wikiUrl: getWikiUrl("Decree of Loyalty"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFr2I05wTZCh3bE5RQVFsGgWIHWxmMyd0rDwVXk_778PgdqqKeFdYO-VDOCVao5M-CHyG4Fki4k7E7-ULkcnSP3FC0wQLajlHdkmdK6p7IYnQIzffqvx5TMBxZlMootmubYoedq39PeXo5mJgjU_gbGFGqjRv3BUcXdKXBAAAA", priceChaos: 1 * 27.6, curr: "div", chance: 30.0, manualState: null },
          { id: "d2", group: "unique", rarity: "unique", imgUrl: "", name: "Decree of Acuity", nameNote: "(Unid)", wikiUrl: getWikiUrl("Decree of Acuity"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEf8VozhdkC_QbupRQXFsGgSMHSx6Cyb9XHgquprt34rgOol6bwNqhnEqFYQXB0Kr_ZIR7AfYHGntgqIiuJLeFRnrBAnqdI9k4ELK6J0mphkeh9b3678FzNJwoK9YR7Pc-2Q4HSXhPfpIUrZkSYfwbmHwWGzfuC1BCQp3BAAAA", priceChaos: 3, curr: "chaos", chance: 26.4, manualState: null },
          { id: "d3", group: "unique", rarity: "unique", imgUrl: "", name: "Decree of Flight", nameNote: "(Unid)", wikiUrl: getWikiUrl("Decree of Flight"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdkK5RO_YMSimvLrsCRg6UMxeTfKw8FV9PdPXFcA1Gnh8DSoOxKhWEBQX9U98oI5wzsNrTsir4iTiVOt0zprTCDfvZOLuwJWac7pkScxEjvtMpH-_04DhZHyoq1g_VcB9tgI_HPwQ-SgpVTJAx_G6PLYvv6fQFOqypRxAAAAA", priceChaos: 3, curr: "chaos", chance: 17.3, manualState: null },
          { id: "d4", group: "unique", rarity: "unique", imgUrl: "", name: "Opportunity", nameNote: "(Unid)", wikiUrl: getWikiUrl("Opportunity"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOvQrDMAyEXyVozhPkAToVOnUKIaixDKL-w5KHYPLusYeCq-nuO3FcBVHUIrBUiEk5BlhA6CgZP47gmiGgp8ZeKcWsJbCeMIOeqcO3U_aoND3Z0vRwKN8W9sZWuNbfGwbTsGWnlHuwXdtgK3iWYx_8INlQULZM5m-hRSdtXb8bZsAhesIAAAA", priceChaos: 5, curr: "chaos", chance: 17.3, manualState: null },
          { id: "d7", group: "extra", rarity: "gem", imgUrl: "", name: "Arbiter's Reach", wikiUrl: getWikiUrl("Arbiter's Reach"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/arbiters-reach", priceChaos: 15, curr: "chaos", chance: 3.0, manualState: null },
          { id: "d8", group: "extra", rarity: "gem", imgUrl: "", name: "Prototype Seventeen", wikiUrl: getWikiUrl("Prototype Seventeen"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/prototype-seventeen", priceChaos: 15, curr: "chaos", chance: 3.0, manualState: null },
          { id: "d9", group: "extra", rarity: "gem", imgUrl: "", name: "Her Declaration", wikiUrl: getWikiUrl("Her Declaration"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/her-declaration", priceChaos: 1 * 27.6, curr: "div", chance: 1.2, manualState: null },
          { id: "d10", group: "extra", rarity: "gem", imgUrl: "", name: "Seraph's Heart", wikiUrl: getWikiUrl("Seraph's Heart"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/seraphs-heart", priceChaos: 1 * 27.6, curr: "div", chance: 1.2, manualState: null }
        ]
      },
      xesht: {
        id: "xesht",
        shortName: "Xesht",
        tabTag: "Breach",
        title: "Xesht, We That Are One",
        subtitle: "Breach Pinnacle · Monastery of the Keepers",
        iconId: "ef_xes_1",
        iconUrl: "",
        killTimeSec: 120,
        simKills: 100,
        entries: [
          { id: "ef_xes_1", qty: 1, rarity: "currency", imgUrl: "", name: "Breachlord Sac", wikiUrl: getWikiUrl("Breachlord Sac"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/breachlord-sac", priceChaos: 1.0 * 27.6, curr: "div" }
        ],
        items: [
          { id: "x1", group: "unique", rarity: "unique", imgUrl: "", name: "Controlled Metamorphosis", nameNote: "(Unid)", wikiUrl: getWikiUrl("Controlled Metamorphosis"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQrDMAwEv1J0zgtyTa99QQlBjWUisC1jKYdi8vfahYKr0-6sWLaCGtqpMFeQbCwJZlDaz4KvQHBNkDBSY4skKxICuduDDKOUfIiywgT2zv3jzo0m10CvbI3P-ovwiz0Ho9KD9VoHWyGy7tvgB8mOkrFncn8TPQZt8_p9AE6PvCTDAAAA", priceChaos: 8 * 27.6, curr: "div", chance: 6.0, manualState: null, variantsOpen: true, variants: DEFAULT_CM_VARIANTS },
          { id: "x2", group: "unique", rarity: "unique", imgUrl: "", name: "Hand of Wisdom and Action", nameNote: "(Unid)", wikiUrl: getWikiUrl("Hand of Wisdom and Action"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClVOOwrDMAy9itGcE2Tr1r1DhhKKassg8A_LGYrJ3SsHCq6m99PjdZCG7RBYO-TSOCdYQcgeFd-B4FwgYSTV7picyd5sLC5HM9jNXvkF2qeMyKNwxWC2ikVUHcXa--w_X39U9hwa1WHs5z7RDpHFviY-QXaUGnsm9zfUYxAdOe4LkPGg-skAAAA", priceChaos: 1.5 * 27.6, curr: "div", chance: 14.0, manualState: null },
          { id: "x3", group: "unique", rarity: "unique", imgUrl: "", name: "The Pandemonius", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Pandemonius"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOvQrDMAyEXyVozhNk696hQ7cQihrLROA_InkoJu9eeSi4mnT3Scc1EEWtAkuDXJRzggWE9nriOxBcMySMZN7zoOmByVHMie1-Bv2UDu5YWKZbrIHU3B5naWv7cfsx23NQOjvYrm2QDSLL_hr0sLKjpOyZ3F89j0GsWp8vLRpJQr8AAAA", priceChaos: 10, curr: "chaos", chance: 10.5, manualState: null },
          { id: "x4", group: "unique", rarity: "unique", imgUrl: "", name: "Xoph's Blood", nameNote: "(Unid)", wikiUrl: getWikiUrl("Xoph's Blood"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOSwrDMAxErxK06SYnyC49RSGE4sQyEcgfLHlRTO5ee1FwtZp5I4apIGq0CCwVYlKKARYQPEs2ByPcMwTjsbFXTNdDpifHaGEG_aROV39gnlZfGLXR3tWqtvrLTejPjlgx92C_98FW8CTne_CDJItByRHav23OsLRd_b5Tut-YvAAAAA", priceChaos: 3, curr: "chaos", chance: 15.5, manualState: null },
          { id: "x5", group: "unique", rarity: "unique", imgUrl: "", name: "Choir of the Storm", nameNote: "(Unid)", wikiUrl: getWikiUrl("Choir of the Storm"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOuwrDMAxFf8VozhdkC926diwhqLFMBH4EWx6Kyb9HHgquJt1z4HIbFEGpBeYG6RROEWYotNeMH09wTRAxkLLHkTib5IwcZF6ScoAJ5Ht290RLZgnVkyjshdr3bj-N0Sp27IVyF-u1DrFB4LJvQx5ethSFHZP9G-jQFx3X7wYV7nOowQAAAA", priceChaos: 2, curr: "chaos", chance: 18.0, manualState: null },
          { id: "x6", group: "unique", rarity: "unique", imgUrl: "", name: "Skin of the Loyal", nameNote: "(Unid)", wikiUrl: getWikiUrl("Skin of the Loyal"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFr2I05wS5QJduHUsoaixTUVsOtjIEk7tHHgquJv334fEbVEXdK8wN8qacBWaotO4F35HgnEAwkbHHl8Xl4PRD7p4PjDCBHluvblgSiRroLlM9269C8YYDR6XSi-VchtggcV1fQx5e9ubkwOT_tgWM1Xb1uwDobpe3vAAAAA", priceChaos: 2, curr: "chaos", chance: 18.0, manualState: null },
          { id: "x7", group: "unique", rarity: "unique", imgUrl: "", name: "Beyond Reach", nameNote: "(Unid)", wikiUrl: getWikiUrl("Beyond Reach"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk7B-0Q5cSimrLVODIwZYLweTfKw8FV9PdO3Fcg6KotcDSIO3KSWCBQq5mfEWCcwbBjYxd6Ejipxuhe8MMeuyd3rk4yhina-UPZQt6nbU92u8FxRsOHJVyD9ZzHWyDzSqegx8kexLlwOT_5gWMxab1-wIPGOf7vwAAAA", priceChaos: 1, curr: "chaos", chance: 18.0, manualState: null },
          { id: "x9", group: "extra", rarity: "currency", imgUrl: "", name: "Xesht's Reliquary Key", wikiUrl: getWikiUrl("Xesht's Reliquary Key"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/xeshts-reliquary-key", priceChaos: 5 * 27.6, curr: "div", chance: 0.5, manualState: null },
          { id: "x8", group: "extra", rarity: "gem", imgUrl: "", name: "Uul-Netol's Embrace", wikiUrl: getWikiUrl("Uul-Netol's Embrace"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/uul-netols-embrace", priceChaos: 15, curr: "chaos", chance: 5.0, manualState: null }
        ]
      },
      bodach: {
        id: "bodach",
        shortName: "The Bodach",
        tabTag: "Ritual · 5×",
        title: "The Bodach",
        subtitle: "Ritual Pinnacle · Caer Tarth (5× Call of the Shadows)",
        iconId: "ef_bod_1",
        iconUrl: "",
        killTimeSec: 120,
        simKills: 100,
        entries: [
          { id: "ef_bod_1", qty: 5, rarity: "currency", imgUrl: "", name: "Call of the Shadows", wikiUrl: getWikiUrl("Call of the Shadows"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/call-of-the-shadows", priceChaos: 10, curr: "chaos" }
        ],
        items: [
          { id: "b1", group: "unique", rarity: "unique", imgUrl: "", name: "Sylvan's Effigy", nameNote: "(Unid)", wikiUrl: getWikiUrl("Sylvan's Effigy"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQrDMAwEvxJ06SUvyL0vyLGEotpyETi2sZSCMfl77ELB1Wl3VixbQRT1EFgqxKQcAywgZI6ML09wzhBwp8bW4j8YbjLdneN3gRm0pG-gkc20GkqaqeHe1-oe9feAwTbs2CvlHmznNtgKO4t5Dn6QbCkoOyb7t8-hl7at3wVCXgkTwAAAAA", priceChaos: 2 * 27.6, curr: "div", chance: 8.0, manualState: null },
          { id: "b2", group: "unique", rarity: "unique", imgUrl: "", name: "Periphery", nameNote: "(Unid)", wikiUrl: getWikiUrl("Periphery"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQrDMAwEv1J0zgvygh4LPZZQlFgmAscyskIIJn-PfSi4Ou3OimULZEPbM4wFJBlLhBEyLbviHAiuASJuVNmLlNNKesIAdqaGnoRqh4h7vFdRm-WoWaurbZ_y-8LoKvYcjLQF0zV1tsDGefl2vpPsKBp7Jvc3z2PIdVq7G--sPbm_AAAA", priceChaos: 1 * 27.6, curr: "div", chance: 12.0, manualState: null },
          { id: "b3", group: "unique", rarity: "unique", imgUrl: "", name: "Forgotten Warden", nameNote: "(Unid)", wikiUrl: getWikiUrl("Forgotten Warden"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFrxI05wQ5QLdCtw4lFDWWg6gtB1kZisndKw-FVJP-f-LrN6iGtleYGpTNuAhMUGnZFV-J4BhBMJN7l6JrMSMZ7qiBBEawz9bJTTljGq6ob5a1OuiRnvhovxOU4HbkZKQdzMd8kg0y1-V50qeV_ZdxZAp_FSOm6vX6fAGPnOafwwAAAA", priceChaos: 3, curr: "chaos", chance: 20.0, manualState: null },
          { id: "b4", group: "unique", rarity: "unique", imgUrl: "", name: "Liminal Coil", nameNote: "(Unid)", wikiUrl: getWikiUrl("Liminal Coil"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk7dqx0KGEosYyCGQ5RAqlmPx7bErBvenuHRxXwBx9N5gK5NU5K0xgtOwbvoTgGEExUWVXTqwowyWzwAj-WRu9vdmcwnBHDZW2rTr1KL_-iyOL09aK-Zi7WCCxLc8ud5YDqXNkCn_fIorVX00nypM9ObwAAAA", priceChaos: 2, curr: "chaos", chance: 25.0, manualState: null },
          { id: "b5", group: "unique", rarity: "unique", imgUrl: "", name: "Vestige of Darkness", nameNote: "(Unid)", wikiUrl: getWikiUrl("Vestige of Darkness"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOQQrDMAwEv2J0zgtybZ9QeimhKLFcRB05WAqlmPw99qHg6rS7I5YtoIa2K4wF0macBEZQWvaMcyQ4BhBcqWZ3UuMXuRTcFfNbSBUGsO_W4I2E5px2dZecPlJBa62lj_J7QfE1DhyNcgPTMXW2wMq6PDvfSfYkxoHJ_60MGLUubHcCJCWrtsYAAAA", priceChaos: 1, curr: "chaos", chance: 35.0, manualState: null },
          { id: "b6", group: "extra", rarity: "currency", imgUrl: "", name: "Carved Majesty", wikiUrl: getWikiUrl("Carved Majesty"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/idols/carved-majesty", priceChaos: 2 * 27.6, curr: "div", chance: 2.0, manualState: null },
          { id: "b7", group: "extra", rarity: "currency", imgUrl: "", name: "Carved Mischief", wikiUrl: getWikiUrl("Carved Mischief"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/idols/carved-mischief", priceChaos: 15, curr: "chaos", chance: 4.0, manualState: null },
          { id: "b8", group: "extra", rarity: "currency", imgUrl: "", name: "Carved Cunning", wikiUrl: getWikiUrl("Carved Cunning"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/idols/carved-cunning", priceChaos: 15, curr: "chaos", chance: 4.0, manualState: null },
          { id: "b9", group: "extra", rarity: "currency", imgUrl: "", name: "Carved Tenacity", wikiUrl: getWikiUrl("Carved Tenacity"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/idols/carved-tenacity", priceChaos: 15, curr: "chaos", chance: 4.0, manualState: null },
          { id: "b10", group: "extra", rarity: "gem", imgUrl: "", name: "Mórrigan's Insight", wikiUrl: getWikiUrl("Mórrigan's Insight"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/morrigans-insight", priceChaos: 15, curr: "chaos", chance: 4.0, manualState: null },
          { id: "b11", group: "extra", rarity: "gem", imgUrl: "", name: "Catha's Brilliance", wikiUrl: getWikiUrl("Catha's Brilliance"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/cathas-brilliance", priceChaos: 15, curr: "chaos", chance: 4.0, manualState: null },
          { id: "b12", group: "extra", rarity: "currency", imgUrl: "", name: "Ritualistic Reliquary Key", wikiUrl: getWikiUrl("Ritualistic Reliquary Key"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/ritualistic-reliquary-key", priceChaos: 5 * 27.6, curr: "div", chance: 0.5, manualState: null }
        ]
      },
      aberration: {
        id: "aberration",
        shortName: "The Aberration",
        tabTag: "Expedition",
        title: "The Aberration",
        subtitle: "Expedition Pinnacle · Verisium Crater",
        iconId: "ef_abe_1",
        iconUrl: "",
        killTimeSec: 120,
        simKills: 100,
        entries: [
          { id: "ef_abe_1", qty: 1, rarity: "currency", imgUrl: "", name: "The Triskelion Reforged", wikiUrl: getWikiUrl("The Triskelion Reforged"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/the-triskelion-reforged", priceChaos: 1.0 * 27.6, curr: "div" }
        ],
        items: [
          { id: "ab1", group: "unique", rarity: "unique", imgUrl: "", name: "Twisted Empyrean", nameNote: "(Unid)", wikiUrl: getWikiUrl("Twisted Empyrean"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk69AvaLcSihLLRWArxlIoweTfYw8FV9PdPXFcATW0XWEqsCXjTWACpXXPuASCcwTBSDV7flmN3HCP6ciEAiPYkRq5LZQzig2PQO5DFbTK2vgqvxcUV2PPwSg3MJ9zZwtE1vXd-U6yIzH2TO5vosegdV67C79skzzDAAAA", priceChaos: 1 * 27.6, curr: "div", chance: 20.0, manualState: null },
          { id: "ab2", group: "unique", rarity: "unique", imgUrl: "", name: "Eyes of the Runefather", nameNote: "(Unid)", wikiUrl: getWikiUrl("Eyes of the Runefather"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClVOOwrDMAy9itGcE2RuL9ChSwlFjZ-pwZGDrQzB5O6xAwVX0_vp8QplZd0yjYXiqj4KjZQxb4k_AXQMJLygavcd2URn9Avz2ASOK0o0kO5r858QXD_mBgexl9e6a_Wr_FIstsrOB0VqxnRMHS20-Dy_O95BbyHqnYf92-o45Lqz3QkPtYnBzAAAAA", priceChaos: 5, curr: "chaos", chance: 35.0, manualState: null },
          { id: "ab3", group: "unique", rarity: "unique", imgUrl: "", name: "The Unleashed", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Unleashed"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACk1OQQrDMAz7SvG5L-gzxrbLKCNrFGpI0hK7gxH69zqHQXyyJFtSJVGnh9BUaduVt0wTCZajuE8EnSNll2DcfcXwyBFOVngaSX97o2_4osAPT4gmZBWTmqMZvur_yOX2ETgqShPmc-5gpcSyvDvcrezNlANbZt8wuCjWrs0FrrvKQMIAAAA", priceChaos: 3, curr: "chaos", chance: 45.0, manualState: null },
          { id: "ab4", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Warding Starlit Ore", wikiUrl: getWikiUrl("Warding Starlit Ore"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/currency/warding-starlit-ore", priceChaos: 10, curr: "chaos", chance: 33.3, manualState: null },
          { id: "ab5", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Venerable Starlit Ore", wikiUrl: getWikiUrl("Venerable Starlit Ore"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/currency/venerable-starlit-ore", priceChaos: 10, curr: "chaos", chance: 33.3, manualState: null },
          { id: "ab6", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Revered Starlit Ore", wikiUrl: getWikiUrl("Revered Starlit Ore"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/currency/revered-starlit-ore", priceChaos: 10, curr: "chaos", chance: 33.4, manualState: null },
          { id: "ab7", group: "extra", rarity: "gem", imgUrl: "", name: "Olroth's Conviction", wikiUrl: getWikiUrl("Olroth's Conviction"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/olroths-conviction", priceChaos: 15, curr: "chaos", chance: 5.0, manualState: null },
          { id: "ab8", group: "extra", rarity: "gem", imgUrl: "", name: "Olroth's Hubris", wikiUrl: getWikiUrl("Olroth's Hubris"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/olroths-hubris", priceChaos: 15, curr: "chaos", chance: 3.5, manualState: null },
          { id: "ab9", group: "extra", rarity: "currency", imgUrl: "", name: "Emergent Protection", wikiUrl: getWikiUrl("Emergent Protection"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/runes/emergent-protection", priceChaos: 20, curr: "chaos", chance: 3.3, manualState: null },
          { id: "ab10", group: "extra", rarity: "currency", imgUrl: "", name: "Emergent Possibility", wikiUrl: getWikiUrl("Emergent Possibility"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/runes/emergent-possibility", priceChaos: 1 * 27.6, curr: "div", chance: 2.0, manualState: null },
          { id: "ab11", group: "extra", rarity: "currency", imgUrl: "", name: "Emergent Vigour", wikiUrl: getWikiUrl("Emergent Vigour"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/runes/emergent-vigour", priceChaos: 2 * 27.6, curr: "div", chance: 0.7, manualState: null },
          { id: "ab12", group: "extra", rarity: "currency", imgUrl: "", name: "Emergent Instinct", wikiUrl: getWikiUrl("Emergent Instinct"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/runes/emergent-instinct", priceChaos: 20, curr: "chaos", chance: 2.0, manualState: null }
        ]
      },
      kulemak: {
        id: "kulemak",
        shortName: "Kulemak",
        tabTag: "Abyss",
        title: "Vessel of Kulemak",
        subtitle: "Abyss Pinnacle · Empowered · The Black Cathedral",
        iconId: "ef_kul_1",
        iconUrl: "",
        killTimeSec: 120,
        simKills: 100,
        entries: [
          { id: "ef_kul_1", qty: 1, rarity: "currency", imgUrl: "", name: "Kulemak's Invitation", wikiUrl: getWikiUrl("Kulemak's Invitation"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/kulemaks-invitation", priceChaos: 1.5 * 27.6, curr: "div" }
        ],
        items: [
          { id: "k1", group: "unique", rarity: "unique", imgUrl: "", name: "Undying Hate", nameNote: "(Unid)", wikiUrl: getWikiUrl("Undying Hate"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOwQrDMAxDf6X43C_oF4ydt9Mow2uUYUjcUruMEvrvSw6DTifrWQgVMmffjIZC8-IyKw1kmLaVXwl09KScUdldwy767i7soJ58Xxq9SUaCWXfFB6ny1lbLHuWXYA0VR0mOtT3GYzzZQllsep786ZQAdYmC8LcucrK6rOkLnlydtb4AAAA", priceChaos: 5 * 27.6, curr: "div", chance: 3.0, manualState: null },
          { id: "k2", group: "unique", rarity: "unique", imgUrl: "", name: "The Master's Reach", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Master's Reach"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEf8Vo6ZIvyNi9S-lWQlFjuRY4TrCUoZj8e-VCwdV0904cV0EUdRcYK6yb8pphBKF5L_hMBMcAGRcydovkLihK5STuSjhHGEDf2zcjjVQ4v9wZsxcLWql13uvvxbjhwMkKWjAdU2crLCzzo_OdZE9ZOTD5v5EBk9jAdh9Id5MDxQAAAA", priceChaos: 2 * 27.6, curr: "div", chance: 2.0, manualState: null },
          { id: "k3", group: "unique", rarity: "unique", imgUrl: "", name: "The Unborn Lich", nameNote: "(Unid)", wikiUrl: getWikiUrl("The Unborn Lich"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVozhdk7tit7VRCUWyZCBw52MpQTP498lBwNenuHcdVKIp6FJgqpF05CUxQyB0Zl0hwjiC4kXnPlYaXLCnLcGe3wgj63Ru4kcUzKvnhoRiCkVZpje_6y6B4swNHpdzAfM6drLBxcZ9Ody97EuXA5P8mBozF5rW7AP67o_DDAAAA", priceChaos: 3, curr: "chaos", chance: 37.0, manualState: null },
          { id: "k4", group: "unique", rarity: "unique", imgUrl: "", name: "Darkness Enthroned", nameNote: "(Unid)", wikiUrl: getWikiUrl("Darkness Enthroned"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAACk2OQQrDQAhFrxJc5wRZlraXKKHYxKHSiRNGsyhD7l5dFMaV_z_5_gZqaIfC1KDsxkVgAqXlqPjKBOcIghu5d8X6EVIdbmLvWoRWGMG-e7A7Cw0XyuZWxHnao_0hSlwmzkY1wHzOnWywsS7PTncrryTGif1XXy9hVq8W8wPgHdq6vwAAAA", priceChaos: 2, curr: "chaos", chance: 58.0, manualState: null },
          { id: "k5", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Ancient Jawbone", wikiUrl: getWikiUrl("Ancient Jawbone"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/abyss/ancient-jawbone", priceChaos: 1.5 * 27.6, curr: "div", chance: 33.3, manualState: null },
          { id: "k6", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Ancient Rib", wikiUrl: getWikiUrl("Ancient Rib"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/abyss/ancient-rib", priceChaos: 1.5 * 27.6, curr: "div", chance: 33.3, manualState: null },
          { id: "k7", group: "guaranteed", guaranteedPool: true, rarity: "currency", imgUrl: "", name: "Ancient Collarbone", wikiUrl: getWikiUrl("Ancient Collarbone"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/abyss/ancient-collarbone", priceChaos: 1.5 * 27.6, curr: "div", chance: 33.4, manualState: null },
          { id: "k8", group: "guaranteed", guaranteedPool: false, rarity: "unique", imgUrl: "", name: "Grip of Kulemak", nameNote: "(Unid)", wikiUrl: getWikiUrl("Grip of Kulemak"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOvQrDMAyEX8VozhNk69ShY8cSipLIRdR_WPIQTN499lBwNd19J46rIIpaBOYKMSnHADMIbSXj6gjOCQJ6auyeOZlozaM48viFCfRIPbithwg68-RPIG28F7a-V_19YNgbtuyUcg-WcxlsBc-yvQc_SN4pKFum_W-gRSdtXL8LqcwslMEAAAA", priceChaos: 3, curr: "chaos", chance: 100.0, manualState: null },
          { id: "k9", group: "extra", rarity: "gem", imgUrl: "", name: "Tecrod's Revenge", wikiUrl: getWikiUrl("Tecrod's Revenge"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/lineage-support-gems/tecrods-revenge", priceChaos: 15, curr: "chaos", chance: 5.0, manualState: null }
        ]
      },
      sevira: {
        id: "sevira",
        shortName: "Sevira",
        tabTag: "3 Signets",
        title: "Sevira, Sovereign of Silas",
        subtitle: "Conquerors Pinnacle · The Sanguar Sanctuary (3 Signets)",
        iconId: "ef_sev_1",
        iconUrl: "",
        killTimeSec: 150,
        simKills: 100,
        entries: [
          { id: "ef_sev_1", qty: 1, rarity: "currency", imgUrl: "", name: "Sevira's First Signet", wikiUrl: getWikiUrl("Sevira's First Signet"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/seviras-first-signet", priceChaos: 1.5 * 27.6, curr: "div" },
          { id: "ef_sev_2", qty: 1, rarity: "currency", imgUrl: "", name: "Sevira's Second Signet", wikiUrl: getWikiUrl("Sevira's Second Signet"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/seviras-second-signet", priceChaos: 1.5 * 27.6, curr: "div" },
          { id: "ef_sev_3", qty: 1, rarity: "currency", imgUrl: "", name: "Sevira's Third Signet", wikiUrl: getWikiUrl("Sevira's Third Signet"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/fragments/seviras-third-signet", priceChaos: 1.5 * 27.6, curr: "div" }
        ],
        items: [
          { id: "s1", group: "unique", rarity: "unique", imgUrl: "", name: "Pale Sovereign's Demand", nameNote: "(Unid)", wikiUrl: getWikiUrl("Pale Sovereign's Demand"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClVOSwrCMBC9SpmNm56g6x5AcClFxmYiA8mkZKaChN7dRBHiW70fj1dADW1XmAqkzTgJTKC07hnvgeAYQTBS9c4YaLikJ2Xih5x0mCmiOBjBXlsrzIwxfYy2WAev5Rd9e56DUW7BciydLBBZ11unO8qOxNgzub-HHoPWdw1vrddOVMIAAAA", priceChaos: 15 * 27.6, curr: "div", chance: 5.0, manualState: null },
          { id: "s2", group: "unique", rarity: "unique", imgUrl: "", name: "Reins of the Lord", nameNote: "(Unid)", wikiUrl: getWikiUrl("Reins of the Lord"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEf8VozhfkGzqUdgyhqLZMBI4cLGUoJv9eeyi4mnT3juMqqKGdCnOFfBhngRmU_FnwnQiuCQR3at6DWNTl6Gwjd8slwAT2OTp6eiyJzN1JAoo10Dtb5VJ_EZSej5yMSgfrtQ6yws7qX4MeXg4kxpEp_G2MmLTt6_cFuMpsd8QAAAA", priceChaos: 3 * 27.6, curr: "div", chance: 10.0, manualState: null },
          { id: "s3", group: "unique", rarity: "unique", imgUrl: "", name: "Belmund's Bane", nameNote: "(Unid)", wikiUrl: getWikiUrl("Belmund's Bane"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEfyVo6ZIvyBj6Dx1KKGosG4GtBEseism_1x4K7k26p-O4CmpoRWGpcJzGh8ACSnvJ-I4E1wyCiRpbKaYi7qbTikIwg33Ozh8sgdx0xxAoN9zrWtuz_gIormHP0Sj3x3Ztg62QWPfX4IeTHYmxZ3J_8zxGbdO6vuk-sH2_AAAA", priceChaos: 5, curr: "chaos", chance: 15.0, manualState: null },
          { id: "s4", group: "unique", rarity: "unique", imgUrl: "", name: "Belmund's Bandolier", nameNote: "(Unid)", wikiUrl: getWikiUrl("Belmund's Bandolier"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOOwrDQAxEr2LUpPEJXLrODYIJiqUFwX7MSluExXePtjA4qjTzpGE6qKE1haVDOUxKhgWU91bxExnOGTImdm_lmFqmh04rZipRuMIM9j0GfBYkpslvzM2R6IGvfmF_cDtINK4DbOd2kx2S6P6-6dsqxNkkCNNfw4BRvd2YHzOVH93CAAAA", priceChaos: 5, curr: "chaos", chance: 15.0, manualState: null },
          { id: "s5", group: "unique", rarity: "unique", imgUrl: "", name: "Cradle of Blood", nameNote: "(Unid)", wikiUrl: getWikiUrl("Cradle of Blood"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOwQoDIQxEf0Vy3i_YW1voT5SlpBohNOpisoci--_VQ8HmNDMvDNNADe1QWBuU3bhkWEHJHxVfQnAukDFRz24Vg5Ar0V2llAAL2Gcf4JIpsXd3QX33dNT1tkf7cczjObIY1QG2c5tsg8Tqn5OfJAfKxpEp_M2LKNqnjfsCkC4o_b8AAAA", priceChaos: 5, curr: "chaos", chance: 15.0, manualState: null },
          { id: "s6", group: "unique", rarity: "unique", imgUrl: "", name: "Penance", nameNote: "(Unid)", wikiUrl: getWikiUrl("Penance"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOsQrDMAxEf6Vozhdk7dStewlFtWUQ2LKx5KGY_HvtIeBqunsnjuughtYU9g65GGeBHZRcq_iJBOcGgokGe5KgOIIN7FsmuGdRV7kY-dtD1GpLJDbyWTj6Xv36RPEDB45GdQbHeSy2Q2J178Uvkv3o5MDk_wYGjDrGzfsBZaVOccEAAAA", priceChaos: 3, curr: "chaos", chance: 20.0, manualState: null },
          { id: "s7", group: "unique", rarity: "unique", imgUrl: "", name: "Sable Edge", nameNote: "(Unid)", wikiUrl: getWikiUrl("Sable Edge"), tradeUrl: "https://www.pathofexile.com/trade2/search/poe2/Conquerors%20of%20Wraeclast/H4sIAAAAAAAAClWOMQrDMAxFrxI05wQZW3qCjiUUNZKLwLFDJBeKyd1jDQVXk96T-PwKamhFYaqQN5OcYALlpez4igzHCAlXbu7uPNzozTCCfTd31_xhy0WHS0Ry71kt6lF_H5io6SDRePfDfMwdVlhFl2fH3SrEySQI01-3gFFbL58TCSrPqrwAAAA", priceChaos: 3, curr: "chaos", chance: 20.0, manualState: null },
          { id: "s8", group: "guaranteed", guaranteedPool: false, rarity: "currency", imgUrl: "", name: "Bloodvial of Sevira", wikiUrl: getWikiUrl("Bloodvial of Sevira"), ninjaUrl: "https://poe.ninja/poe2/economy/conquerorsofwraeclast/currency/bloodvial-of-sevira", priceChaos: 1.5 * 27.6, curr: "div", chance: 100.0, manualState: null }
        ]
      }
    };

    const BOSS_ORDER = ["tangmazu", "arbiter", "divinity", "xesht", "bodach", "aberration", "kulemak", "sevira"];
    const clone = (o) => (o === undefined ? undefined : JSON.parse(JSON.stringify(o)));
    const normCurr = (c) => (c === "chaos" ? "chaos" : "div");
    const round1 = (v) => Math.max(0, Math.round((parseFloat(v) || 0) * 10) / 10);
    const sanitizeDec = (raw) => {
      let s = String(raw || "").replace(/,/g, ".").replace(/[^0-9.]/g, "");
      const idx = s.indexOf(".");
      if (idx !== -1) s = s.slice(0, idx + 1) + s.slice(idx + 1).replace(/\./g, "");
      return s;
    };
    const parseDecVal = (raw) => {
      const s = sanitizeDec(raw);
      return (s === "" || s === ".") ? NaN : parseFloat(s);
    };

    function buildDefaultBossState(bossId) {
      const def = BOSS_DEFS[bossId];
      return {
        killTimeSec: def.killTimeSec,
        simKills: def.simKills,
        entries: clone(def.entries),
        items: clone(def.items)
      };
    }

    function buildDefaultState() {
      const bosses = {};
      BOSS_ORDER.forEach(id => { bosses[id] = buildDefaultBossState(id); });
      return {
        activeBoss: "tangmazu",
        divRate: 27.6,
        dimThresholdChaos: 5,
        masters: { doryani: false, jado: false },
        variantPrices: {},
        variantLinks: {},
        icons: {},
        bosses
      };
    }

    function mergeBossState(bossId, savedBoss, rate) {
      const def = BOSS_DEFS[bossId];
      const sb = savedBoss && typeof savedBoss === "object" ? savedBoss : {};
      const savedEntries = Array.isArray(sb.entries) ? sb.entries : [];
      const entryById = Object.fromEntries(savedEntries.map(e => [e.id, e]));
      const entries = def.entries.map(ed => {
        const se = entryById[ed.id];
        const priceChaos = se && Number.isFinite(se.priceChaos) ? se.priceChaos : ed.priceChaos;
        return { ...clone(ed), qty: ed.qty || 1, priceChaos, curr: se ? normCurr(se.curr) : ed.curr };
      });
      const savedItems = Array.isArray(sb.items) ? sb.items : [];
      const itemById = Object.fromEntries(savedItems.map(i => [i.id, i]));
      const items = def.items.map(idDef => {
        const si = itemById[idDef.id];
        const priceChaos = si && Number.isFinite(si.priceChaos) ? si.priceChaos : (si && Number.isFinite(si.price) ? (si.curr === "chaos" ? round1(si.price) : round1(si.price) * rate) : idDef.priceChaos);
        const manualState = si && (si.manualState === "disabled" || si.manualState === "enabled") ? si.manualState : null;
        return {
          ...clone(idDef),
          priceChaos,
          curr: si ? normCurr(si.curr) : idDef.curr,
          manualState,
          variantsOpen: si && typeof si.variantsOpen === "boolean" ? si.variantsOpen : true,
          variantsOpenWhenLow: false,
          variants: idDef.variants ? clone(idDef.variants) : undefined
        };
      });
      return {
        killTimeSec: Math.max(1, parseInt(sb.killTimeSec, 10) || def.killTimeSec),
        simKills: Math.max(1, parseInt(sb.simKills, 10) || def.simKills),
        entries,
        items
      };
    }

    function loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        let prevRaw = null;
        if (!raw) {
          for (const k of PREV_STORAGE_KEYS) {
            const val = localStorage.getItem(k);
            if (val) { prevRaw = val; break; }
          }
        }
        if (raw || prevRaw) {
          const p = JSON.parse(raw || prevRaw);
          const rate = Math.max(1, round1(p.divRate) || 27.6);
          const dimThresholdChaos = round1(p.dimThresholdChaos ?? 5);
          const masters = { doryani: Boolean(p.masters && p.masters.doryani), jado: Boolean(p.masters && p.masters.jado) };
          if (masters.doryani) masters.jado = false;
          const variantPrices = (p.variantPrices && typeof p.variantPrices === "object") ? { ...p.variantPrices } : {};
          delete variantPrices.rf_raven;
          const variantLinks = (p.variantLinks && typeof p.variantLinks === "object") ? { ...p.variantLinks } : {};
          const icons = (p.icons && typeof p.icons === "object") ? { ...p.icons } : {};
          const bosses = {};
          BOSS_ORDER.forEach(id => {
            const bs = mergeBossState(id, p.bosses && p.bosses[id], rate);
            if (prevRaw) {
              bs.items.forEach(it => { it.manualState = null; });
            }
            bosses[id] = bs;
          });
          return {
            activeBoss: BOSS_DEFS[p.activeBoss] ? p.activeBoss : "tangmazu",
            divRate: rate,
            dimThresholdChaos,
            masters,
            variantPrices,
            variantLinks,
            icons,
            bosses
          };
        }
        const legacyRaw = localStorage.getItem(LEGACY_STORAGE_KEY);
        if (legacyRaw) {
          const lp = JSON.parse(legacyRaw);
          const rate = Math.max(1, round1(lp.divRate) || 27.6);
          const base = buildDefaultState();
          base.divRate = rate;
          base.dimThresholdChaos = round1(lp.dimThresholdChaos ?? 5);
          base.masters = { doryani: Boolean(lp.masters && lp.masters.doryani), jado: Boolean(lp.masters && lp.masters.jado) };
          if (base.masters.doryani) base.masters.jado = false;
          base.bosses.tangmazu = mergeBossState("tangmazu", {
            killTimeSec: lp.killTimeSec,
            simKills: lp.simKills,
            entries: Number.isFinite(lp.entryChaos) ? [{ id: "ef_tang_1", priceChaos: lp.entryChaos, curr: normCurr(lp.entryCurr) }] : [],
            items: lp.items
          }, rate);
          return base;
        }
      } catch {}
      return buildDefaultState();
    }

    let state = loadState();
    let syncInFlight = false;
    const saveState = () => { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch {} };
    const getBossDef = (bossId = state.activeBoss) => BOSS_DEFS[bossId] || BOSS_DEFS.tangmazu;
    const getBossState = (bossId = state.activeBoss) => state.bosses[bossId] || state.bosses.tangmazu;
    const getRate = () => Math.max(1, round1(state.divRate) || 27.6);
    const chaosToDiv = (c) => (parseFloat(c) || 0) / getRate();
    const displayPrice = (chaosVal, curr) => {
      const c = parseFloat(chaosVal) || 0;
      return curr === "chaos" ? round1(c) : round1(c / getRate());
    };
    const getEntryChaos = (bossState) => (bossState.entries || []).reduce((sum, e) => sum + (parseFloat(e.priceChaos) || 0) * (e.qty || 1), 0);

    function applyDivRate(newRate) {
      const oldRate = getRate();
      const nextRate = Math.max(1, round1(newRate));
      if (!Number.isFinite(nextRate) || nextRate === oldRate) return;
      const ratio = nextRate / oldRate;
      BOSS_ORDER.forEach(bid => {
        const bs = state.bosses[bid];
        if (!bs) return;
        bs.entries.forEach(e => { if (e.curr === "div") e.priceChaos = (parseFloat(e.priceChaos) || 0) * ratio; });
        bs.items.forEach(it => { if (it.curr === "div") it.priceChaos = (parseFloat(it.priceChaos) || 0) * ratio; });
      });
      state.divRate = nextRate;
    }

    const isLow = (item) => {
      if (item.manualState === "disabled") return true;
      if (item.manualState === "enabled") return false;
      const t = round1(state.dimThresholdChaos);
      if (t <= 0) return false;
      const p = round1(item.priceChaos);
      return p < t;
    };
    const getEff = (item) => {
      const base = parseFloat(item.chance) || 0;
      if (item.group === "unique" && state.masters.doryani) return { base, eff: base * 1.25, boosted: true };
      if (item.group === "extra" && item.rarity === "gem" && state.masters.jado) return { base, eff: Math.min(100, base * JADO_MULT), boosted: true };
      return { base, eff: base, boosted: false };
    };
    const fmtDiv = (v, s = false) => `${s && v > 0 ? "+" : ""}${(Number.isFinite(v) ? v : 0).toFixed(2)} Div`;
    const fmtDivS = (v, s = false) => `${s && v > 0 ? "+" : ""}${(Number.isFinite(v) ? v : 0).toFixed(1)} Div`;
    const fmtPct = (v) => `${parseFloat((Number.isFinite(v) ? v : 0).toFixed(2))}%`;
    const fmtSec = (s) => s < 60 ? `${Math.round(s)}s` : s < 3600 ? `${Math.round(s / 60)}m` : `${(s / 3600).toFixed(1)}h`;
    const variantPriceChaos = (vid) => {
      const vp = state.variantPrices && state.variantPrices[vid];
      if (!vp) return -1;
      const p = parseFloat(vp.price);
      if (!Number.isFinite(p) || p < 0) return -1;
      return normCurr(vp.curr) === "chaos" ? p : p * getRate();
    };
    const isVariantsOpen = (item, low = isLow(item)) => {
      if (!Array.isArray(item.variants) || item.variants.length === 0) return false;
      return low ? item.variantsOpenWhenLow === true : item.variantsOpen !== false;
    };
    const getVariantTradeUrl = (v) => (state.variantLinks && state.variantLinks[v.id]) || v.tradeUrl;
    const formatVariantPriceHtml = (vid) => {
      const vp = state.variantPrices && state.variantPrices[vid];
      if (!vp || !Number.isFinite(parseFloat(vp.price))) {
        return `<span class="variant-price is-empty" data-variant-price="${esc(vid)}" title="Price-check only (не входит в EV)">—</span>`;
      }
      const c = normCurr(vp.curr);
      const val = round1(vp.price);
      const cls = c === "chaos" ? "is-chaos" : "is-div";
      const lbl = c === "chaos" ? `${val} Chaos` : `${val} Div`;
      return `<span class="variant-price ${cls}" data-variant-price="${esc(vid)}" title="Live price-check с Trade (не считается в профит)">${lbl}</span>`;
    };
    const esc = (s) => String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    const getInitials = (name) => {
      const words = String(name || "?").replace(/[^A-Za-z0-9\s]/g, "").trim().split(/\s+/).filter(Boolean);
      if (words.length >= 2) return (words[0][0] + words[1][0]).toUpperCase();
      return (words[0] || "?").slice(0, 2).toUpperCase();
    };
    const resolveIcon = (id, fallbackUrl) => (state.icons && id && state.icons[id]) || fallbackUrl || "";
    const imgHtml = (item) => {
      const src = resolveIcon(item.id, item.imgUrl);
      const rarity = item.rarity || "unique";
      const initials = esc(getInitials(item.name));
      if (!src) return `<span class="icon-fallback rarity-${rarity}">${initials}</span>`;
      return `<img src="${esc(src)}" alt="${esc(item.name)}" referrerpolicy="no-referrer" loading="eager" onerror="this.style.display='none';if(this.nextElementSibling)this.nextElementSibling.style.display='grid';" /><span class="icon-fallback rarity-${rarity}" style="display:none">${initials}</span>`;
    };
    const bossTabIconHtml = (def) => {
      const src = resolveIcon(def.iconId, def.iconUrl);
      const initials = esc(getInitials(def.shortName));
      if (!src) return `<span class="icon-fallback rarity-currency">${initials}</span>`;
      return `<img src="${esc(src)}" alt="${esc(def.shortName)}" referrerpolicy="no-referrer" onerror="this.style.display='none';if(this.nextElementSibling)this.nextElementSibling.style.display='grid';" /><span class="icon-fallback rarity-currency" style="display:none">${initials}</span>`;
    };

    function normalCdf(z) {
      const t = 1 / (1 + 0.2316419 * Math.abs(z));
      const d = 0.3989423 * Math.exp(-z * z / 2);
      const p = d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
      return z >= 0 ? 1 - p : p;
    }

    function computeEvForBoss(bossState) {
      const pool = bossState.items.filter(i => i.group === "unique");
      const guarPool = bossState.items.filter(i => i.group === "guaranteed" && i.guaranteedPool);
      const guarFixed = bossState.items.filter(i => i.group === "guaranteed" && !i.guaranteedPool);
      const extras = bossState.items.filter(i => i.group === "extra");

      const poolSum = pool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0);
      const poolNorm = poolSum > 0 ? poolSum : 100;
      let baseUniqueEv = 0;
      pool.forEach(item => {
        if (isLow(item)) return;
        baseUniqueEv += chaosToDiv(item.priceChaos) * ((parseFloat(item.chance) || 0) / poolNorm);
      });
      const doryaniMult = state.masters.doryani ? 1.25 : 1.0;
      const uniqueEv = baseUniqueEv * doryaniMult;

      let guaranteedEv = 0;
      if (guarPool.length > 0) {
        const gSum = guarPool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0) || 100;
        guarPool.forEach(item => {
          if (isLow(item)) return;
          guaranteedEv += chaosToDiv(item.priceChaos) * ((parseFloat(item.chance) || 0) / gSum);
        });
      }
      guarFixed.forEach(item => {
        if (isLow(item)) return;
        guaranteedEv += chaosToDiv(item.priceChaos) * ((parseFloat(item.chance) || 0) / 100);
      });

      let extraEv = 0;
      extras.forEach(item => {
        if (isLow(item)) return;
        const p = (item.rarity === "gem" && state.masters.jado)
          ? Math.min(100, (parseFloat(item.chance) || 0) * JADO_MULT)
          : (parseFloat(item.chance) || 0);
        extraEv += chaosToDiv(item.priceChaos) * (p / 100);
      });

      return { evTotal: uniqueEv + guaranteedEv + extraEv, uniqueEv, guaranteedEv, extraEv, poolSum };
    }

    function computeProfitStats(bossState, runs, entryDiv) {
      const pool = bossState.items.filter(i => i.group === "unique");
      const guarPool = bossState.items.filter(i => i.group === "guaranteed" && i.guaranteedPool);
      const guarFixed = bossState.items.filter(i => i.group === "guaranteed" && !i.guaranteedPool);
      const extras = bossState.items.filter(i => i.group === "extra");

      const poolSum = pool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0) || 100;
      const doryaniMult = state.masters.doryani ? 1.25 : 1.0;

      let pMean = 0, pM2 = 0;
      const pItems = pool.map(it => ({
        prob: (parseFloat(it.chance) || 0) / poolSum,
        val: isLow(it) ? 0 : chaosToDiv(it.priceChaos)
      }));
      pItems.forEach(x => { pMean += x.prob * x.val; });
      pItems.forEach(x => { pM2 += x.prob * Math.pow(x.val - pMean, 2); });

      const eRolls = doryaniMult;
      const varRolls = state.masters.doryani ? (0.25 * 0.75) : 0;
      const poolMeanPerKill = eRolls * pMean;
      const poolVarPerKill = eRolls * pM2 + varRolls * pMean * pMean;

      let guarMeanPerKill = 0, guarVarPerKill = 0;
      if (guarPool.length > 0) {
        const gSum = guarPool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0) || 100;
        let gMean = 0, gM2 = 0;
        const gItems = guarPool.map(it => ({
          prob: (parseFloat(it.chance) || 0) / gSum,
          val: isLow(it) ? 0 : chaosToDiv(it.priceChaos)
        }));
        gItems.forEach(x => { gMean += x.prob * x.val; });
        gItems.forEach(x => { gM2 += x.prob * Math.pow(x.val - gMean, 2); });
        guarMeanPerKill += gMean;
        guarVarPerKill += gM2;
      }
      guarFixed.forEach(it => {
        const p = Math.min(1, (parseFloat(it.chance) || 0) / 100);
        const v = isLow(it) ? 0 : chaosToDiv(it.priceChaos);
        guarMeanPerKill += p * v;
        guarVarPerKill += p * (1 - p) * v * v;
      });

      let extraMeanPerKill = 0, extraVarPerKill = 0;
      extras.forEach(it => {
        const p = (it.rarity === "gem" && state.masters.jado)
          ? Math.min(1, ((parseFloat(it.chance) || 0) * JADO_MULT) / 100)
          : (parseFloat(it.chance) || 0) / 100;
        const v = isLow(it) ? 0 : chaosToDiv(it.priceChaos);
        extraMeanPerKill += p * v;
        extraVarPerKill += p * (1 - p) * v * v;
      });

      const evPerKill = poolMeanPerKill + guarMeanPerKill + extraMeanPerKill;
      const varPerKill = poolVarPerKill + guarVarPerKill + extraVarPerKill;
      const totalMean = runs * evPerKill;
      const totalCost = runs * entryDiv;
      const totalNet = totalMean - totalCost;
      const totalVar = runs * varPerKill;
      const totalSd = Math.sqrt(Math.max(0, totalVar));
      const z = totalSd > 1e-12 ? (totalCost - totalMean) / totalSd : 0;
      const winPct = totalSd <= 1e-12
        ? (totalMean > totalCost ? 100 : 0)
        : Math.max(0, Math.min(100, (1 - normalCdf(z)) * 100));

      return {
        poolMeanPerKill, poolVarPerKill,
        guarMeanPerKill, guarVarPerKill,
        extraMeanPerKill: extraMeanPerKill + guarMeanPerKill,
        extraVarPerKill: extraVarPerKill + guarVarPerKill,
        evPerKill, varPerKill, totalMean, totalCost, totalNet, totalSd, z, winPct,
        doryaniMult, jadoMult: state.masters.jado ? JADO_MULT : 1.0
      };
    }

    const KW_PATTERN = /\b(Evasion Rating|Deflection Rating|Deflect|Runic Ward|Attack Speed|Cast Speed|Skill Speed|Dexterity|Strength|Intelligence|Chaos Damage|Chaos Resistance|Fire Damage|Cold Resistance|Lightning Resistance|Elemental Damage|Elemental Archon|Physical Damage|Attacks|Spells|Crushing Fear|Cull|Raven-Touched|Movement Penalties|Movement Speed|Armour|Energy Shield|Life|Mana|Spirit|Presence|Gruelling Madness|Mist Raven|Spiralling Conspiracy|Dark Whisper|Hexproof|Cursed|Minions|Companions|Gigantic|Fragment Self|Fractured Mimics?|Lucky|Pinnacle Bosses|Unique item|Lineage Supports?|Citadel|Revive|Dodge Roll|Overencumbrance|Immobilise|Immobilised|Radius|Critical Hit|Chilled|Ash|Sockets?)\b/g;
    const formatKw = (line) => esc(line).replace(KW_PATTERN, '<span class="tt-kw">$1</span>');

    const elBossTabs = document.getElementById("bossTabs");
    const elLootPanel = document.getElementById("lootPanel");
    const elEntryList = document.getElementById("entryList");
    const elLootBody = document.getElementById("lootBody");
    const elTooltip = document.getElementById("poeTooltip");

    function showToast(msg) {
      const el = document.getElementById("toast");
      el.textContent = msg; el.classList.add("show");
      clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove("show"), 2400);
    }

    function sortBossItems(bossState) {
      const sc = (i) => ({ l: isLow(i) ? 1 : 0, p: chaosToDiv(i.priceChaos), e: isLow(i) ? 0 : chaosToDiv(i.priceChaos) * (getEff(i).eff / 100) });
      const cmp = (a, b) => { const sa = sc(a), sb = sc(b); return sa.l - sb.l || sb.p - sa.p || sb.e - sa.e; };
      bossState.items = [
        ...bossState.items.filter(i => i.group === "unique").sort(cmp),
        ...bossState.items.filter(i => i.group === "guaranteed").sort(cmp),
        ...bossState.items.filter(i => i.group === "extra").sort(cmp)
      ];
    }

    function sortAllBosses() {
      BOSS_ORDER.forEach(bid => sortBossItems(state.bosses[bid]));
    }

    function renderStatic() {
      document.getElementById("avatarDoryani").innerHTML = imgHtml(ATLAS_MASTERS.master_doryani);
      document.getElementById("avatarJado").innerHTML = imgHtml(ATLAS_MASTERS.master_jado);
    }

    function renderBossTabs() {
      elBossTabs.innerHTML = BOSS_ORDER.map(bid => {
        const def = BOSS_DEFS[bid];
        const bs = state.bosses[bid];
        const entryDiv = chaosToDiv(getEntryChaos(bs));
        const { evTotal } = computeEvForBoss(bs);
        const sec = Math.max(1, Math.round(parseFloat(bs.killTimeSec) || def.killTimeSec));
        const dph = (evTotal - entryDiv) * (3600 / sec);
        const pCls = dph > 0.15 ? "pos" : (dph < -0.15 ? "neg" : "neutral");
        const isAct = bid === state.activeBoss ? " active" : "";
        return `<button type="button" class="boss-tab${isAct}" data-boss-id="${bid}">
          <div class="boss-tab-top">
            <div class="boss-tab-icon">${bossTabIconHtml(def)}</div>
            <div class="boss-tab-name">${esc(def.shortName)}</div>
          </div>
          <div class="boss-tab-bottom">
            <span class="boss-tab-sub">${esc(def.tabTag || def.subtitle)}</span>
            <span class="boss-tab-profit ${pCls}" data-tab-profit="${bid}">${fmtDivS(dph, true)}/h</span>
          </div>
        </button>`;
      }).join("");
    }

    function formatEntryHint(entry) {
      const qty = entry.qty || 1;
      const totalChaos = (parseFloat(entry.priceChaos) || 0) * qty;
      if (qty > 1) {
        return entry.curr === "chaos"
          ? `${qty}× ≈ ${round1(chaosToDiv(totalChaos))} Div`
          : `${qty}× = ${round1(chaosToDiv(totalChaos))} Div`;
      }
      return entry.curr === "chaos"
        ? `≈ ${round1(chaosToDiv(entry.priceChaos))} Div`
        : `≈ ${round1(entry.priceChaos)} Chaos`;
    }

    function renderBossHeader() {
      const def = getBossDef();
      const bs = getBossState();
      if (elLootPanel) elLootPanel.dataset.boss = def.id;
      document.getElementById("bossTitleHeader").textContent = def.title;
      document.getElementById("bossSubtitle").textContent = def.subtitle;

      const rowsHtml = bs.entries.map(entry => {
        const qty = entry.qty || 1;
        const subHint = formatEntryHint(entry);
        const isDivHint = qty > 1 || entry.curr === "chaos";
        const linkHtml = entry.ninjaUrl
          ? `<a class="item-trade-link" href="${esc(entry.ninjaUrl)}" target="_blank" rel="noopener noreferrer">Ninja &#8599;</a>`
          : `<a class="item-trade-link" href="${esc(entry.tradeUrl || TRADE_BASE_URL)}" target="_blank" rel="noopener noreferrer">Trade &#8599;</a>`;
        return `<div class="entry-row" data-entry-id="${entry.id}">
          <span class="entry-qty">${qty}×</span>
          <a class="item-cell" href="${esc(entry.wikiUrl)}" target="_blank" rel="noopener noreferrer" data-tooltip-id="${entry.id}">
            <div class="item-thumb">${imgHtml(entry)}</div>
            <span class="item-name-text rarity-currency">${esc(entry.name)}</span>
          </a>
          ${linkHtml}
          <div class="entry-price-stack">
            <div class="input-group">
              <input type="text" inputmode="decimal" autocomplete="off" value="${displayPrice(entry.priceChaos, entry.curr)}" data-entry-price="${entry.id}" />
              <button type="button" class="curr-toggle ${entry.curr === "chaos" ? "chaos" : ""}" data-entry-curr="${entry.id}">${entry.curr === "chaos" ? "Chaos" : "Div"}</button>
            </div>
            <span class="entry-sub-hint ${isDivHint ? "is-div" : ""}" data-entry-hint="${entry.id}">${subHint}</span>
          </div>
        </div>`;
      }).join("");

      elEntryList.innerHTML = rowsHtml;
    }

    function syncIgnorePresets() {
      const cur = round1(state.dimThresholdChaos);
      document.querySelectorAll("#ignorePresets .ignore-preset-btn").forEach(btn => {
        btn.classList.toggle("active", parseFloat(btn.dataset.threshold) === cur);
      });
    }

    function syncTop() {
      const bs = getBossState();
      document.getElementById("divRate").value = getRate();
      document.getElementById("dimThreshold").value = round1(state.dimThresholdChaos);
      syncIgnorePresets();
      document.getElementById("killTime").value = bs.killTimeSec;
      document.getElementById("simKills").value = bs.simKills;
      document.getElementById("simRange").value = Math.min(1000, Math.max(1, bs.simKills));
      document.getElementById("btnMasterDoryani").classList.toggle("active", state.masters.doryani);
      document.getElementById("statusDoryani").textContent = state.masters.doryani ? "ON" : "OFF";
      document.getElementById("btnMasterJado").classList.toggle("active", state.masters.jado);
      document.getElementById("statusJado").textContent = state.masters.jado ? "ON" : "OFF";
    }

    function renderTable() {
      const bs = getBossState();
      elLootBody.innerHTML = "";
      const addGroup = (title, items) => {
        if (!items.length) return;
        const hdr = document.createElement("tr"); hdr.className = "group-row";
        hdr.innerHTML = `<td colspan="4">${title}</td>`; elLootBody.appendChild(hdr);
        items.forEach(item => {
          const low = isLow(item);
          const hasVar = Array.isArray(item.variants) && item.variants.length > 0;
          const openVar = isVariantsOpen(item, low);
          const tr = document.createElement("tr");
          tr.className = "item-row" + (low ? " low-value" : "") + (openVar ? " has-variants" : "");
          tr.dataset.id = item.id;
          const curDisp = `${displayPrice(item.priceChaos, item.curr)} ${item.curr === "chaos" ? "Chaos" : "Div"}`;
          const uiTip = low ? `Включить обратно в расчёт (${curDisp})` : `Исключить из расчёта (цена ${curDisp} сохранится)`;
          const actionLink = item.ninjaUrl
            ? `<a class="item-trade-link" href="${esc(item.ninjaUrl)}" target="_blank" rel="noopener noreferrer" data-ninja-id="${item.id}">Ninja &#8599;</a>`
            : `<a class="item-trade-link" href="${esc(item.tradeUrl || TRADE_BASE_URL)}" target="_blank" rel="noopener noreferrer">Trade &#8599;</a>`;
          tr.innerHTML = `
            <td class="td-name"><div class="name-row-flex">
              <a class="item-cell" href="${esc(item.wikiUrl)}" target="_blank" rel="noopener noreferrer" data-tooltip-id="${item.id}">
                <div class="item-thumb">${imgHtml(item)}</div>
                <span class="item-name-text rarity-${item.rarity}">${esc(item.name)}</span>
                ${item.nameNote ? `<span class="item-note-inline">${esc(item.nameNote)}</span>` : ""}
              </a>
              ${actionLink}
              ${hasVar ? `<button type="button" class="variant-toggle-btn" data-action="toggleVariants">${item.variants.length} variants ${openVar ? "&#9662;" : "&#9656;"}</button>` : ""}
            </div></td>
            <td class="td-price"><div class="price-cell-wrap">
              <div class="input-group">
                <input type="text" inputmode="decimal" autocomplete="off" value="${displayPrice(item.priceChaos, item.curr)}" data-field="price" />
                <button type="button" class="curr-toggle ${item.curr === "chaos" ? "chaos" : ""}" data-action="toggleCurr">${item.curr === "chaos" ? "Chaos" : "Div"}</button>
              </div>
              <button type="button" class="disable-btn ${low ? "enable-mode" : ""}" data-action="${low ? "enableItem" : "disableItem"}" data-ui-tip="${esc(uiTip)}">${low ? "Enable" : "Disable"}</button>
            </div></td>
            <td class="td-chance"><span class="chance-main" data-chance-main>${fmtPct(item.chance)}</span><span class="chance-base" data-chance-base style="display:none"></span></td>
            <td class="td-ev"><span class="ev-main" data-ev-val>0.00 Div</span><span class="ev-ignored" data-ev-ignored style="display:none">ignored</span></td>
          `;
          elLootBody.appendChild(tr);
          if (hasVar) {
            const vr = document.createElement("tr");
            vr.className = "variants-row" + (low ? " low-value" : "");
            vr.dataset.parentId = item.id;
            const collapseCls = openVar ? "" : " is-collapsed";
            const sortedVariants = item.variants
              .map((v, idx) => ({ v, idx, p: variantPriceChaos(v.id) }))
              .sort((a, b) => b.p - a.p || a.idx - b.idx)
              .map(x => x.v);
            vr.innerHTML = `<td colspan="4"><div class="variants-collapse${collapseCls}"><div class="variants-collapse-inner"><div class="variants-list">${sortedVariants.map(v => `<a class="variant-link ${v.cls}" href="${esc(getVariantTradeUrl(v))}" target="_blank" rel="noopener noreferrer" title="${esc(v.modStat || v.label)}"><span>${esc(v.label)}</span><span class="variant-right">${formatVariantPriceHtml(v.id)}<span class="variant-trade-lbl">Trade &#8599;</span></span></a>`).join("")}</div></div></div></td>`;
            elLootBody.appendChild(vr);
          }
        });
      };
      const uniqueItems = bs.items.filter(i => i.group === "unique");
      const guarItems = bs.items.filter(i => i.group === "guaranteed");
      const extraItems = bs.items.filter(i => i.group === "extra");

      addGroup(state.masters.doryani ? `Main Boss Unique Pool (<span class="group-boost-inline">1 + 25% bonus unique</span>)` : `Main Boss Unique Pool (1 unique / kill)`, uniqueItems);
      addGroup(`Guaranteed Drops (No Doryani / Jado boost)`, guarItems);
      addGroup(state.masters.jado ? `Additional Drops (<span class="group-boost-inline">${JADO_MULT}× Lineage Supports</span>)` : `Additional Drops`, extraItems);
    }

    function renderFormulaBox(n, entryDiv, st) {
      const box = document.getElementById("formulaBox");
      if (!box) return;
      box.innerHTML = `
        <div><strong>1. Средний доход за 1 килл:</strong></div>
        <div><code>EV = EV_pool + EV_extra</code> = <strong>${st.poolMeanPerKill.toFixed(2)} + ${st.extraMeanPerKill.toFixed(2)} = ${st.evPerKill.toFixed(2)} Div</strong></div>
        <div class="formula-note">EV_pool — осн. пул уников (Doryani: ×${st.doryaniMult.toFixed(2)}); EV_extra — гарант. и доп. дроп (Jado: ×${st.jadoMult.toFixed(2)} только на Lineage-гемы).</div>
        <div><code>Net = EV − Entry</code> = ${st.evPerKill.toFixed(2)} − ${entryDiv.toFixed(2)} = <strong>${(st.evPerKill - entryDiv) >= 0 ? "+" : ""}${(st.evPerKill - entryDiv).toFixed(2)} Div</strong></div>
        <div class="formula-row"><strong>2. Разброс дропа (дисперсия Var):</strong></div>
        <div><code>Var = Var_pool + Var_extra</code> = ${st.poolVarPerKill.toFixed(2)} + ${st.extraVarPerKill.toFixed(2)} = ${st.varPerKill.toFixed(2)}</div>
        <div><code>σ₁ = √Var</code> = <strong>${Math.sqrt(st.varPerKill).toFixed(2)} Div</strong></div>
        <div class="formula-note">σ₁ — на сколько Div обычно «скачет» лут за 1 килл из-за редкого дорогого дропа.</div>
        <div class="formula-row"><strong>3. Шанс плюса за N = ${n} забегов:</strong></div>
        <div><code>σ_N = √N × σ₁</code> = √${n} × ${Math.sqrt(st.varPerKill).toFixed(2)} = <strong>${st.totalSd.toFixed(2)} Div</strong></div>
        <div><code>Z = (Cost − Loot) / σ_N</code> = (${st.totalCost.toFixed(1)} − ${st.totalMean.toFixed(1)}) / ${st.totalSd.toFixed(2)} = <strong>${st.z.toFixed(2)}</strong></div>
        <div><code>Win % = (1 − Φ(Z)) × 100%</code> = <strong>${st.winPct.toFixed(1)}%</strong></div>
        <div class="formula-note">Z — на сколько разбросов безубыточность далеко от среднего лута (минус = в плюсе). Φ(Z) — функция норм. распределения. На 1–20 ранах оценка примерная из-за редкого джекпота.</div>
      `;
    }

    function updateBossTabBadges() {
      BOSS_ORDER.forEach(bid => {
        const badge = elBossTabs.querySelector(`[data-tab-profit="${bid}"]`);
        if (!badge) return;
        const def = BOSS_DEFS[bid];
        const bs = state.bosses[bid];
        const entryDiv = chaosToDiv(getEntryChaos(bs));
        const { evTotal } = computeEvForBoss(bs);
        const sec = Math.max(1, Math.round(parseFloat(bs.killTimeSec) || def.killTimeSec));
        const dph = (evTotal - entryDiv) * (3600 / sec);
        badge.textContent = `${fmtDivS(dph, true)}/h`;
        badge.className = "boss-tab-profit " + (dph > 0.15 ? "pos" : (dph < -0.15 ? "neg" : "neutral"));
      });
    }

    function recalc() {
      const def = getBossDef();
      const bs = getBossState();
      const entryChaos = getEntryChaos(bs);
      const entryDiv = chaosToDiv(entryChaos);
      const sec = Math.max(1, Math.round(parseFloat(bs.killTimeSec) || def.killTimeSec));
      const kph = 3600 / sec;

      bs.entries.forEach(entry => {
        const hint = elEntryList.querySelector(`[data-entry-hint="${entry.id}"]`);
        if (hint) {
          hint.textContent = formatEntryHint(entry);
          hint.classList.toggle("is-div", (entry.qty || 1) > 1 || entry.curr === "chaos");
        }
      });
      const totalLine = document.getElementById("entryTotalLine");
      if (totalLine) {
        totalLine.textContent = `${fmtDiv(entryDiv)} (≈ ${round1(entryChaos)} Chaos)`;
      }

      const pool = bs.items.filter(i => i.group === "unique");
      const poolSum = pool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0) || 100;
      const guarPool = bs.items.filter(i => i.group === "guaranteed" && i.guaranteedPool);
      const guarPoolSum = guarPool.reduce((acc, it) => acc + (parseFloat(it.chance) || 0), 0) || 100;
      const doryaniMult = state.masters.doryani ? 1.25 : 1.0;

      let ignored = 0;
      bs.items.forEach(item => {
        const low = isLow(item); if (low) ignored++;
        const isUnique = item.group === "unique";
        const isGuar = item.group === "guaranteed";
        const hasVar = Array.isArray(item.variants) && item.variants.length > 0;
        const openVar = isVariantsOpen(item, low);
        const baseChance = parseFloat(item.chance) || 0;

        let effChance = baseChance;
        let boosted = false;
        let ev = 0;

        if (isUnique) {
          effChance = baseChance * doryaniMult;
          boosted = state.masters.doryani;
          if (!low) ev = chaosToDiv(item.priceChaos) * (baseChance / poolSum) * doryaniMult;
        } else if (isGuar) {
          effChance = baseChance;
          boosted = false;
          if (!low) {
            ev = item.guaranteedPool
              ? chaosToDiv(item.priceChaos) * (baseChance / guarPoolSum)
              : chaosToDiv(item.priceChaos) * (baseChance / 100);
          }
        } else {
          boosted = item.rarity === "gem" && state.masters.jado;
          effChance = boosted ? Math.min(100, baseChance * JADO_MULT) : baseChance;
          if (!low) ev = chaosToDiv(item.priceChaos) * (effChance / 100);
        }

        const tr = elLootBody.querySelector(`tr.item-row[data-id="${item.id}"]`);
        if (tr) {
          tr.classList.toggle("low-value", low);
          tr.classList.toggle("has-variants", openVar);
          const btn = tr.querySelector(".disable-btn");
          const curDisp = `${displayPrice(item.priceChaos, item.curr)} ${item.curr === "chaos" ? "Chaos" : "Div"}`;
          btn.textContent = low ? "Enable" : "Disable";
          btn.dataset.action = low ? "enableItem" : "disableItem";
          btn.dataset.uiTip = low ? `Включить обратно в расчёт (${curDisp})` : `Исключить из расчёта (цена ${curDisp} сохранится)`;
          btn.classList.toggle("enable-mode", low);
          const cm = tr.querySelector("[data-chance-main]"), cb = tr.querySelector("[data-chance-base]");
          cm.textContent = fmtPct(effChance); cm.classList.toggle("boosted", boosted);
          cb.style.display = boosted ? "block" : "none"; cb.textContent = boosted ? `base ${fmtPct(baseChance)}` : "";
          const evEl = tr.querySelector("[data-ev-val]"), igEl = tr.querySelector("[data-ev-ignored]");
          if (evEl) { evEl.textContent = fmtDiv(ev); evEl.style.display = low ? "none" : ""; }
          if (igEl) {
            const isManualDis = item.manualState === "disabled";
            igEl.textContent = isManualDis ? "disabled" : "ignored";
            igEl.classList.toggle("is-manual", isManualDis);
            igEl.style.display = low ? "inline" : "none";
          }
          if (hasVar) {
            const vBtn = tr.querySelector(".variant-toggle-btn");
            if (vBtn) vBtn.innerHTML = `${item.variants.length} variants ${openVar ? "&#9662;" : "&#9656;"}`;
          }
        }
        const vr = elLootBody.querySelector(`tr.variants-row[data-parent-id="${item.id}"]`);
        if (vr) {
          vr.classList.toggle("low-value", low);
          const vBox = vr.querySelector(".variants-collapse");
          if (vBox) vBox.classList.toggle("is-collapsed", !openVar);
        }
      });

      document.getElementById("ignoredCountHint").textContent = `${ignored} ignored`;
      syncIgnorePresets();
      const { evTotal } = computeEvForBoss(bs);

      const netPerKill = evTotal - entryDiv;
      const n = Math.max(1, parseInt(bs.simKills, 10) || 1);
      const totalSessionCost = entryDiv * n;
      const totalSessionLoot = evTotal * n;
      const totalSessionNet = netPerKill * n;
      const hourlyEntryCost = entryDiv * kph;
      const dph = netPerKill * kph;

      const banner = document.getElementById("verdictBanner");
      banner.classList.remove("profit", "loss", "neutral");
      if (dph > 0.15) { banner.classList.add("profit"); document.getElementById("verdictPill").textContent = "Profitable"; }
      else if (dph < -0.15) { banner.classList.add("loss"); document.getElementById("verdictPill").textContent = "Loss"; }
      else { banner.classList.add("neutral"); document.getElementById("verdictPill").textContent = "Break-even"; }

      document.getElementById("divPerHourVal").textContent = `${fmtDivS(dph, true)}/h`;
      document.getElementById("hourlyTotalCostLine").textContent = `Pace: ${kph.toFixed(1)} kills/h · Entry: ${hourlyEntryCost.toFixed(1)} Div/h`;

      const nk = document.getElementById("netProfitVal");
      nk.textContent = fmtDiv(netPerKill, true);
      nk.className = "kpi-val " + (netPerKill > 0.005 ? "pos" : netPerKill < -0.005 ? "neg" : "div-txt");
      document.getElementById("grossEvSub").textContent = `Gross: ${fmtDiv(evTotal)}`;
      document.getElementById("entryCostPerKillVal").textContent = fmtDiv(entryDiv);

      document.getElementById("simDurationHint").textContent = `≈ ${fmtSec(n * sec)}`;
      document.getElementById("simCost").textContent = `${totalSessionCost.toFixed(1)} Div`;
      document.getElementById("simRev").textContent = `${totalSessionLoot.toFixed(1)} Div`;
      const sn = document.getElementById("simNet");
      sn.textContent = `${totalSessionNet >= 0 ? "+" : ""}${totalSessionNet.toFixed(1)} Div`;
      sn.className = "s-val " + (totalSessionNet > 0 ? "pos" : totalSessionNet < 0 ? "neg" : "div-txt");

      const currentStats = computeProfitStats(bs, n, entryDiv);
      renderFormulaBox(n, entryDiv, currentStats);

      const milestones = [1, 10, 20, 50, 100, 250];
      const mGrid = document.getElementById("milestonesGrid");
      if (mGrid) {
        mGrid.innerHTML = milestones.map(runs => {
          const st = computeProfitStats(bs, runs, entryDiv);
          const cls = st.totalNet > 0.05 ? "pos" : st.totalNet < -0.05 ? "neg" : "div-txt";
          const pCls = st.winPct > 80 ? "pos" : (st.winPct < 80 ? "neg" : "");
          const isAct = runs === n ? " active" : "";
          const tip = [
            `Cost = ${runs} × ${entryDiv.toFixed(2)} = ${st.totalCost.toFixed(1)} Div`,
            `Expected Loot = ${runs} × ${st.evPerKill.toFixed(2)} = ${st.totalMean.toFixed(1)} Div`,
            `Net = ${st.totalNet >= 0 ? "+" : ""}${st.totalNet.toFixed(1)} Div`,
            `SD (σ) = √(${runs} × ${st.varPerKill.toFixed(2)}) = ${st.totalSd.toFixed(2)} Div`,
            `Z = (${st.totalCost.toFixed(1)} − ${st.totalMean.toFixed(1)}) / ${st.totalSd.toFixed(2)} = ${st.z.toFixed(2)}`,
            `Win % = (1 − Φ(${st.z.toFixed(2)})) × 100 = ${st.winPct.toFixed(1)}%`
          ].join("\n");
          return `<div class="milestone-card${isAct}" data-runs="${runs}" data-ui-title="${runs} ${runs === 1 ? "run" : "runs"} — расчёт" data-ui-tip="${esc(tip)}">
            <div class="milestone-top">${runs} · ${fmtSec(runs * sec)}</div>
            <div class="milestone-net ${cls}">${st.totalNet >= 0 ? "+" : ""}${st.totalNet.toFixed(1)} Div</div>
            <div class="milestone-prob ${pCls}">Win ${st.winPct.toFixed(0)}%</div>
          </div>`;
        }).join("");
      }

      updateBossTabBadges();
      saveState();
    }

    function findTooltipObj(id) {
      if (ATLAS_MASTERS[id]) return ATLAS_MASTERS[id];
      const bs = getBossState();
      return bs.entries.find(x => x.id === id) || bs.items.find(x => x.id === id) || null;
    }

    function positionTooltip(clientX, clientY) {
      const pad = 12;
      const offset = 18;
      elTooltip.style.left = `${pad}px`;
      elTooltip.style.top = `${pad}px`;
      const rect = elTooltip.getBoundingClientRect();
      const w = rect.width || 396;
      const h = rect.height || 320;
      let left = clientX + offset;
      if (left + w + pad > window.innerWidth) left = clientX - w - offset;
      left = Math.max(pad, Math.min(window.innerWidth - w - pad, left));

      let top = clientY - 24;
      if (top + h + pad > window.innerHeight) top = window.innerHeight - h - pad;
      if (top < pad) top = pad;
      elTooltip.style.left = `${Math.round(left)}px`;
      elTooltip.style.top = `${Math.round(top)}px`;
    }

    function hideTooltip() { elTooltip.classList.remove("visible"); }
    document.addEventListener("mouseleave", hideTooltip);
    document.addEventListener("scroll", hideTooltip, true);

    document.addEventListener("mousemove", (e) => {
      const uiTipEl = e.target.closest("[data-ui-tip]");
      const t = e.target.closest("[data-tooltip-id]");
      if (uiTipEl && !t) {
        const title = uiTipEl.dataset.uiTitle || "Info";
        const lines = esc(uiTipEl.dataset.uiTip).split("\n");
        const isMulti = lines.length > 1;
        elTooltip.className = "poe-tooltip visible rarity-ui";
        elTooltip.innerHTML = `<div class="tt-header"><div class="tt-name">${esc(title)}</div></div><div class="tt-content" style="${isMulti ? "text-align:left;font-size:12px;line-height:1.45" : ""}">${lines.map(l => `<div>${l}</div>`).join("")}</div>`;
        positionTooltip(e.clientX, e.clientY);
        return;
      }
      if (!t) { hideTooltip(); return; }
      const id = t.dataset.tooltipId;
      const obj = findTooltipObj(id);
      if (!obj) return;
      const meta = RICH_ITEMS[id] || {};
      const baseTitle = obj.base || meta.base || "";
      const itemClass = obj.itemClass || meta.itemClass || "";
      const showClass = itemClass && itemClass.toLowerCase() !== baseTitle.toLowerCase();
      const implicitNorm = (meta.implicit || "").trim().toLowerCase();
      const seenStats = new Set();
      const allStats = (obj.stats && obj.stats.length ? obj.stats : (meta.stats || [])).filter(s => {
        const key = String(s || "").trim().toLowerCase();
        if (!key || key === implicitNorm || seenStats.has(key)) return false;
        seenStats.add(key);
        return true;
      });
      const artUrl = resolveIcon(obj.id, obj.imgUrl);
      elTooltip.className = `poe-tooltip visible rarity-${obj.rarity || "unique"}`;
      elTooltip.innerHTML = `
        <div class="tt-header">
          <div class="tt-name">${esc(obj.name)}</div>
          ${baseTitle ? `<div style="font-size:14.5px;font-weight:600;color:inherit;opacity:.92">${esc(baseTitle)}</div>` : ""}
        </div>
        <div class="tt-content">
          ${showClass ? `<div style="color:#a69d95;font-size:12.5px;margin-bottom:4px">${esc(itemClass)}</div>` : ""}
          ${(meta.props && meta.props.length) ? `<div class="tt-props">${meta.props.map(p => `<div>${formatKw(p)}</div>`).join("")}</div>` : ""}
          ${meta.req ? `<div class="tt-req">Requires: <strong>${esc(meta.req)}</strong></div>` : ""}
          ${meta.implicit ? `<div class="tt-implicit">${formatKw(meta.implicit)}</div>` : ""}
          ${allStats.length ? `<div class="tt-mods">${allStats.map(s => s.toLowerCase() === "corrupted" ? `<div class="mod-corrupted">Corrupted</div>` : `<div>${formatKw(s)}</div>`).join("")}</div>` : ""}
          ${meta.flavour ? `<div style="margin-top:10px;color:var(--poe-flavour);font-style:italic;font-size:12.5px">${esc(meta.flavour)}</div>` : ""}
          ${artUrl ? `<div class="tt-art-bottom"><img src="${esc(artUrl)}" alt="${esc(obj.name)}" referrerpolicy="no-referrer" onerror="this.style.display='none'" /></div>` : ""}
        </div>
      `;
      positionTooltip(e.clientX, e.clientY);
    });

    function switchBoss(bossId) {
      if (!BOSS_DEFS[bossId] || bossId === state.activeBoss) return;
      state.activeBoss = bossId;
      sortBossItems(getBossState());
      renderBossTabs();
      renderBossHeader();
      syncTop();
      renderTable();
      recalc();
    }

    elBossTabs.addEventListener("click", e => {
      const tab = e.target.closest(".boss-tab");
      if (!tab) return;
      switchBoss(tab.dataset.bossId);
    });

    elEntryList.addEventListener("input", e => {
      const eid = e.target.dataset.entryPrice;
      if (!eid) return;
      const entry = getBossState().entries.find(x => x.id === eid);
      if (!entry) return;
      const clean = sanitizeDec(e.target.value);
      if (e.target.value !== clean) e.target.value = clean;
      if (clean === "" || clean === ".") return;
      const v = parseDecVal(clean);
      const num = Number.isFinite(v) ? Math.max(0, v) : 0;
      entry.priceChaos = entry.curr === "chaos" ? num : num * getRate();
      recalc();
    });
    elEntryList.addEventListener("focusout", e => {
      const eid = e.target.dataset.entryPrice;
      if (!eid) return;
      const entry = getBossState().entries.find(x => x.id === eid);
      if (!entry) return;
      const v = parseDecVal(e.target.value);
      const num = Number.isFinite(v) ? round1(v) : 0;
      entry.priceChaos = entry.curr === "chaos" ? num : num * getRate();
      e.target.value = String(displayPrice(entry.priceChaos, entry.curr));
      recalc();
    });
    elEntryList.addEventListener("click", e => {
      const btn = e.target.closest("[data-entry-curr]");
      if (!btn) return;
      const entry = getBossState().entries.find(x => x.id === btn.dataset.entryCurr);
      if (!entry) return;
      entry.curr = entry.curr === "div" ? "chaos" : "div";
      renderBossHeader();
      recalc();
    });

    document.getElementById("btnToggleFormula").addEventListener("click", (e) => {
      const box = document.getElementById("formulaBox");
      const open = box.classList.toggle("open");
      e.currentTarget.classList.toggle("active", open);
    });

    document.getElementById("btnMasterDoryani").addEventListener("click", () => {
      state.masters.doryani = !state.masters.doryani;
      if (state.masters.doryani) state.masters.jado = false;
      syncTop(); renderTable(); recalc();
    });
    document.getElementById("btnMasterJado").addEventListener("click", () => {
      state.masters.jado = !state.masters.jado;
      if (state.masters.jado) state.masters.doryani = false;
      syncTop(); renderTable(); recalc();
    });

    const divRateEl = document.getElementById("divRate");
    divRateEl.addEventListener("input", e => {
      const v = parseFloat(e.target.value);
      if (Number.isFinite(v) && v >= 1) {
        applyDivRate(v);
        renderBossHeader(); renderTable(); recalc();
      }
    });
    divRateEl.addEventListener("blur", () => {
      state.divRate = getRate();
      syncTop(); renderBossHeader(); renderTable(); recalc();
    });

    const dimThresholdEl = document.getElementById("dimThreshold");
    dimThresholdEl.addEventListener("input", e => {
      const raw = e.target.value.trim();
      if (raw === "") {
        state.dimThresholdChaos = 0;
        getBossState().items.forEach(it => { it.manualState = null; it.variantsOpenWhenLow = false; });
        sortBossItems(getBossState()); renderTable(); recalc();
        return;
      }
      state.dimThresholdChaos = round1(raw);
      getBossState().items.forEach(it => { it.manualState = null; it.variantsOpenWhenLow = false; });
      sortBossItems(getBossState()); renderTable(); recalc();
    });
    dimThresholdEl.addEventListener("blur", e => {
      e.target.value = String(round1(state.dimThresholdChaos));
      syncIgnorePresets();
    });

    document.getElementById("ignorePresets").addEventListener("click", e => {
      const btn = e.target.closest(".ignore-preset-btn");
      if (!btn) return;
      state.dimThresholdChaos = round1(btn.dataset.threshold);
      dimThresholdEl.value = state.dimThresholdChaos;
      getBossState().items.forEach(it => { it.manualState = null; it.variantsOpenWhenLow = false; });
      sortBossItems(getBossState()); renderTable(); recalc();
    });

    const killTimeEl = document.getElementById("killTime");
    killTimeEl.addEventListener("input", e => {
      const d = e.target.value.replace(/[^\d]/g, "");
      if (e.target.value !== d) e.target.value = d;
      const v = parseInt(d, 10);
      if (v >= 1) { getBossState().killTimeSec = v; recalc(); }
    });
    killTimeEl.addEventListener("blur", e => {
      const bs = getBossState();
      bs.killTimeSec = Math.max(1, parseInt(bs.killTimeSec, 10) || getBossDef().killTimeSec);
      e.target.value = String(bs.killTimeSec);
      recalc();
    });

    const simRangeEl = document.getElementById("simRange");
    const simKillsEl = document.getElementById("simKills");
    simRangeEl.addEventListener("input", e => {
      const bs = getBossState();
      bs.simKills = Math.max(1, parseInt(e.target.value, 10) || 100);
      simKillsEl.value = bs.simKills;
      recalc();
    });
    simKillsEl.addEventListener("input", e => {
      const raw = e.target.value.trim();
      if (raw === "") return;
      const v = parseInt(raw, 10);
      if (Number.isFinite(v) && v >= 1) {
        getBossState().simKills = v;
        simRangeEl.value = Math.min(1000, v);
        recalc();
      }
    });
    simKillsEl.addEventListener("blur", e => {
      const bs = getBossState();
      bs.simKills = Math.max(1, parseInt(e.target.value, 10) || bs.simKills || 1);
      e.target.value = String(bs.simKills);
      simRangeEl.value = Math.min(1000, bs.simKills);
      recalc();
    });

    elLootBody.addEventListener("input", e => {
      const tr = e.target.closest("tr.item-row"); if (!tr) return;
      const item = getBossState().items.find(x => x.id === tr.dataset.id); if (!item) return;
      if (e.target.dataset.field === "price") {
        const clean = sanitizeDec(e.target.value);
        if (e.target.value !== clean) e.target.value = clean;
        if (clean === "" || clean === ".") return;
        const v = parseDecVal(clean);
        const num = Number.isFinite(v) ? Math.max(0, v) : 0;
        item.priceChaos = item.curr === "chaos" ? num : num * getRate();
        if (item.manualState === "disabled" && round1(item.priceChaos) >= round1(state.dimThresholdChaos)) {
          item.manualState = null;
        }
        recalc();
      }
    });
    elLootBody.addEventListener("focusout", e => {
      if (!e.target.matches('input[data-field="price"]')) return;
      const tr = e.target.closest("tr.item-row"); if (!tr) return;
      const item = getBossState().items.find(x => x.id === tr.dataset.id); if (!item) return;
      const v = parseDecVal(e.target.value);
      const num = Number.isFinite(v) ? round1(v) : 0;
      item.priceChaos = item.curr === "chaos" ? num : num * getRate();
      if (item.manualState === "disabled" && round1(item.priceChaos) >= round1(state.dimThresholdChaos)) {
        item.manualState = null;
      }
      e.target.value = String(displayPrice(item.priceChaos, item.curr));
      recalc();
    });
    elLootBody.addEventListener("keydown", e => {
      if (e.key === "Enter" && e.target.matches('input[data-field="price"]')) { sortBossItems(getBossState()); renderTable(); recalc(); }
    });
    elLootBody.addEventListener("click", e => {
      const btn = e.target.closest("button[data-action]"); if (!btn) return;
      const tr = btn.closest("tr.item-row"); if (!tr) return;
      const bs = getBossState();
      const item = bs.items.find(x => x.id === tr.dataset.id); if (!item) return;
      const a = btn.dataset.action;
      if (a === "toggleCurr") {
        item.curr = item.curr === "div" ? "chaos" : "div";
        renderTable(); recalc();
      } else if (a === "disableItem") {
        item.manualState = "disabled";
        item.variantsOpenWhenLow = false;
        renderTable(); recalc();
        showToast(`${item.name} disabled`);
      } else if (a === "enableItem") {
        const p = round1(item.priceChaos);
        const t = round1(state.dimThresholdChaos);
        item.manualState = (t > 0 && p < t) ? "enabled" : null;
        renderTable(); recalc();
        showToast(`${item.name} enabled (${displayPrice(item.priceChaos, item.curr)} ${item.curr === "chaos" ? "Chaos" : "Div"})`);
      } else if (a === "toggleVariants") {
        const low = isLow(item);
        if (low) {
          item.variantsOpenWhenLow = !(item.variantsOpenWhenLow === true);
        } else {
          item.variantsOpen = item.variantsOpen === false;
        }
        const openVar = isVariantsOpen(item, low);
        btn.innerHTML = `${item.variants.length} variants ${openVar ? "&#9662;" : "&#9656;"}`;
        tr.classList.toggle("has-variants", openVar);
        const vr = elLootBody.querySelector(`tr.variants-row[data-parent-id="${item.id}"]`);
        const box = vr && vr.querySelector(".variants-collapse");
        if (box) box.classList.toggle("is-collapsed", !openVar);
        else renderTable();
        saveState();
      }
    });

    async function syncLivePrices(silent = false) {
      if (syncInFlight) return;
      syncInFlight = true;
      const btn = document.getElementById("btnSyncPrices");
      btn.classList.add("spinning");
      setTimeout(() => btn.classList.remove("spinning"), 400);
      try {
        if (PRICE_API_URL) {
          const res = await fetch(PRICE_API_URL + "?t=" + Date.now(), { cache: "no-store" });
          if (res.ok) {
            const data = await res.json();
            const rawRate = parseFloat(data && data.divRate);
            if (Number.isFinite(rawRate) && rawRate >= 1) {
              applyDivRate(rawRate);
            }

            if (data && data.entries && typeof data.entries === "object") {
              BOSS_ORDER.forEach(bid => {
                const apiBossEntries = data.entries[bid];
                if (!apiBossEntries || typeof apiBossEntries !== "object") return;
                state.bosses[bid].entries.forEach(entry => {
                  const row = apiBossEntries[entry.id];
                  if (!row || typeof row !== "object") return;
                  const rawP = parseFloat(row.price);
                  if (Number.isFinite(rawP) && rawP >= 0) {
                    const c = normCurr(row.curr || "div");
                    const rounded = round1(rawP);
                    entry.priceChaos = c === "chaos" ? rounded : rounded * getRate();
                    entry.curr = c;
                  }
                });
              });
            } else if (data && data.entryCost != null) {
              const rawEntry = parseFloat(data.entryCost);
              const tangEntry = state.bosses.tangmazu.entries[0];
              if (tangEntry && Number.isFinite(rawEntry) && rawEntry >= 0) {
                const c = normCurr(data.entryCurr || "div");
                const rounded = round1(rawEntry);
                tangEntry.priceChaos = c === "chaos" ? rounded : rounded * getRate();
                if (!silent) tangEntry.curr = c;
              }
            }

            if (data && data.prices && typeof data.prices === "object") {
              BOSS_ORDER.forEach(bid => {
                state.bosses[bid].items.forEach(it => {
                  const row = data.prices[it.id];
                  if (!row || typeof row !== "object") return;
                  const rawP = parseFloat(row.price);
                  if (Number.isFinite(rawP) && rawP >= 0) {
                    const c = normCurr(row.curr);
                    const rounded = round1(rawP);
                    it.priceChaos = c === "chaos" ? rounded : rounded * getRate();
                    it.curr = c;
                    if (!silent && it.manualState === "disabled" && round1(it.priceChaos) >= round1(state.dimThresholdChaos)) {
                      it.manualState = null;
                    }
                  }
                });
              });
            }

            if (data && data.variantPrices && typeof data.variantPrices === "object") {
              const nextVp = {};
              Object.entries(data.variantPrices).forEach(([vid, row]) => {
                if (!row || typeof row !== "object") return;
                const rawP = parseFloat(row.price);
                if (Number.isFinite(rawP) && rawP >= 0) {
                  nextVp[vid] = { price: round1(rawP), curr: normCurr(row.curr) };
                }
              });
              state.variantPrices = nextVp;
            }

            if (data && data.variantLinks && typeof data.variantLinks === "object") {
              const nextVl = {};
              Object.entries(data.variantLinks).forEach(([vid, url]) => {
                if (typeof url === "string" && url.startsWith("https://")) nextVl[vid] = url;
              });
              state.variantLinks = nextVl;
            }

            if (data && data.icons && typeof data.icons === "object") {
              const nextIcons = { ...(state.icons || {}) };
              Object.entries(data.icons).forEach(([id, url]) => {
                if (typeof url === "string" && url.startsWith("http")) nextIcons[id] = url;
              });
              state.icons = nextIcons;
            }

            sortAllBosses(); renderBossTabs(); renderBossHeader(); syncTop(); renderTable(); recalc(); saveState();
            if (!silent) showToast("Prices synced for all 8 bosses");
            return;
          }
        }
      } catch {
        // fallback below
      } finally {
        syncInFlight = false;
      }
      sortBossItems(getBossState()); renderTable(); recalc();
      if (!silent) showToast("Sorted by value (live API unavailable)");
    }

    document.getElementById("btnSyncPrices").addEventListener("click", () => syncLivePrices(false));

    document.getElementById("btnReset").addEventListener("click", () => {
      const bid = state.activeBoss;
      state.bosses[bid] = buildDefaultBossState(bid);
      sortBossItems(getBossState()); renderBossTabs(); renderBossHeader(); syncTop(); renderTable(); recalc();
      showToast(`Reset ${getBossDef().shortName} to defaults`);
    });

    document.getElementById("milestonesGrid").addEventListener("click", e => {
      const card = e.target.closest(".milestone-card");
      if (!card) return;
      const runs = parseInt(card.dataset.runs, 10);
      if (runs >= 1) { getBossState().simKills = runs; syncTop(); recalc(); }
    });

    sortAllBosses(); renderStatic(); renderBossTabs(); renderBossHeader(); syncTop(); renderTable(); recalc();
    syncLivePrices(true);
  </script>
</body>
</html>
