import json
from datetime import datetime, timezone
from pathlib import Path

out_path = Path("data/prices.json")
out_path.parent.mkdir(parents=True, exist_ok=True)

# Пока каркас: сюда позже добавим реальный запрос к источнику цен PoE 2
# Важно: не пишем сюда 0 и не кладём ключи, по которым нет точной цены
payload = {
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "divRate": 20,
    "entryCost": 3.6,
    "entryCurr": "div",
    "prices": {}
}

if out_path.exists():
    try:
        current = json.loads(out_path.read_text(encoding="utf-8"))
        if isinstance(current.get("prices"), dict) and not payload["prices"]:
            payload["prices"] = current["prices"]
    except Exception:
        pass

out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
