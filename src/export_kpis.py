import json
import pandas as pd
from pathlib import Path
from analytics import load_cleaned_data

def export_kpi_snapshot(
    clean_csv: str = "data/processed/retail_mobility_clean.csv",
    output_json: str = "reports/kpi_snapshot.json",
) -> Path:
    df = load_cleaned_data(clean_csv)
    snapshot = {
        "total_records": int(len(df)),
        "unique_zones": int(df["zone"].nunique()),
        "unique_stores": int(df["store_id"].nunique()),
        "total_foot_traffic": int(df["foot_traffic"].sum()),
        "avg_dwell_mins": round(float(df["avg_dwell_mins"].mean()), 2),
        "total_transactions": int(df["transactions"].sum()),
        "total_revenue": round(float(df["revenue"].sum()), 2),
        "overall_conversion_pct": round(float((df["transactions"].sum() / df["foot_traffic"].sum()) * 100), 2),
    }
    out = Path(output_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")
    return out

if __name__ == "__main__":
    kpi_file = export_kpi_snapshot()
    print("Exported KPI snapshot to:", kpi_file)
    print(kpi_file.read_text(encoding="utf-8"))
