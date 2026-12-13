import argparse
import json
import sys
from datetime import date, datetime

def summarize_subs(subs: list[dict], within_days: int = 14, today: date | None = None) -> dict:
    ref = today or date.today()
    monthly = 0.0
    due_soon = []
    for s in subs:
        price = float(s.get("price", 0))
        cycle = s.get("cycle", "monthly").lower()
        monthly += price / 12.0 if cycle == "yearly" else price
        if s.get("date"):
            d = datetime.strptime(s["date"], "%Y-%m-%d").date()
            diff = (d - ref).days
            if 0 <= diff <= within_days:
                due_soon.append({"name": s.get("name", ""), "days_left": diff, "date": s["date"]})
    return {"monthly_total": round(monthly, 2), "annual_total": round(monthly * 12, 2), "due_soon": due_soon}

def main():
    p = argparse.ArgumentParser(description="Calculate monthly/annual subscription cost and upcoming renewals offline.")
    p.add_argument("json_file")
    p.add_argument("--days", type=int, default=14)
    args = p.parse_args()
    with open(args.json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    subs = data.get("subs", data if isinstance(data, list) else [])
    print(json.dumps(summarize_subs(subs, args.days), indent=2))

if __name__ == "__main__":
    sys.exit(main())
