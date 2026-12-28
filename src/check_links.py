from __future__ import annotations

import csv
import json
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

REPOS = [
    ("01","Nigeria-Inflation-Cost-Of-Living-Pulse","https://github.com/Blueeloop/Nigeria-Inflation-Cost-Of-Living-Pulse"),
    ("02","Nigeria-vs-Peers-25-Years-of-Growth","https://github.com/Blueeloop/Nigeria-vs-Peers-25-Years-of-Growth"),
    ("03","Nigerian-Banking-Sector-Health-Check","https://github.com/Blueeloop/Nigerian-Banking-Sector-Health-Check"),
    ("04","Mapping-Health-Facility-Access","https://github.com/Blueeloop/Mapping-Health-Facility-Access"),
    ("05","Immunization-Coverage-Nigeria-vs-Africa","https://github.com/Blueeloop/Immunization-Coverage-Nigeria-vs-Africa"),
    ("06","Tech-Worker-Salary-Benchmark","https://github.com/Blueeloop/Tech-Worker-Salary-Benchmark"),
    ("07","Data-Quality-Auditor","https://github.com/Blueeloop/Data-Quality-Auditor"),
    ("08","E-Commerce-SQL-Analytics","https://github.com/Blueeloop/E-Commerce-SQL-Analytics"),
    ("09","Checkout-Conversion-Guardrail-Study","https://github.com/Blueeloop/Checkout-Conversion-Guardrail-Study"),
    ("10","Bank-Customer-Churn-Prediction","https://github.com/Blueeloop/Bank-Customer-Churn-Prediction"),
    ("11","Loan-Default-Risk-Model","https://github.com/Blueeloop/Loan-Default-Risk-Model"),
    ("12","Fraud-Detection-Under-Class-Imbalance","https://github.com/Blueeloop/Fraud-Detection-Under-Class-Imbalance"),
    ("13","Nigeria-Power-Reliability-Story","https://github.com/Blueeloop/Nigeria-Power-Reliability-Story"),
    ("14","Nigeria-Health-Budget-Dashboard","https://github.com/Blueeloop/Nigeria-Health-Budget-Dashboard"),
    ("15","Retail-Demand-Forecasting","https://github.com/Blueeloop/Retail-Demand-Forecasting"),
    ("16","Naira-FX-Rate-Forecasting","https://github.com/Blueeloop/Naira-FX-Rate-Forecasting"),
    ("17","Inflation-Nowcasting","https://github.com/Blueeloop/Inflation-Nowcasting"),
    ("18","Disease-Outbreak-Forecasting","https://github.com/Blueeloop/Disease-Outbreak-Forecasting"),
    ("19","SME-Customer-Segmentation","https://github.com/Blueeloop/SME-Customer-Segmentation"),
    ("20","Explainable-Churn-Fairness","https://github.com/Blueeloop/Explainable-Churn-Fairness"),
    ("21","Credit-Scorecard-Monitoring","https://github.com/Blueeloop/Credit-Scorecard-Monitoring"),
    ("22","Nigeria-News-Sentiment-Topics","https://github.com/Blueeloop/Nigeria-News-Sentiment-Topics"),
    ("23","Recommendation-Engine","https://github.com/Blueeloop/Recommendation-Engine"),
    ("24","Hierarchical-Demand-Forecasting","https://github.com/Blueeloop/Hierarchical-Demand-Forecasting"),
    ("25","Streaming-Transaction-Anomaly-Detection","https://github.com/Blueeloop/Streaming-Transaction-Anomaly-Detection"),
    ("26","Credit-Risk-Scoring-Service","https://github.com/Blueeloop/Credit-Risk-Scoring-Service"),
    ("27","Transfer-Learning-Malaria-Detection","https://github.com/Blueeloop/Transfer-Learning-Malaria-Detection"),
    ("28","Rent-Transport-Geospatial-Analysis","https://github.com/Blueeloop/Rent-Transport-Geospatial-Analysis"),
    ("29","Nigeria-Economic-Social-Pulse","https://github.com/Blueeloop/Nigeria-Economic-Social-Pulse"),
]


def main() -> None:
    rows = []
    for day, name, url in REPOS:
        try:
            r = requests.get(url, timeout=20, headers={"User-Agent":"portfolio-link-check"})
            status = r.status_code
        except Exception as e:
            status = str(e)
        ok = status == 200
        rows.append({"day": day, "repo": name, "url": url, "status": status, "ok": ok})
        print(day, name, status)
    with (OUT / "link_check.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    (OUT / "link_check.json").write_text(json.dumps(rows, indent=2))
    bad = [r for r in rows if not r["ok"]]
    print(f"total={len(rows)} ok={len(rows)-len(bad)} bad={len(bad)}")


if __name__ == "__main__":
    main()
