import json
import pandas as pd

from app.rule_engine import analyze_row, classify_scenario
from app.llm_engine import generate_insight


def process_row(row):
    analysis = analyze_row(row)
    scenario = classify_scenario(row, analysis)

    llm_output = generate_insight(row, analysis)

    try:
        llm_json = json.loads(llm_output)
    except:
        llm_json = {
            "insight": "Parsing error",
            "recommendation": "N/A",
            "confidence": "Low"
        }

    return {
        "risk_level": analysis["risk_level"],
        "scenario": scenario,
        "factors": analysis["factors"],
        "insight": llm_json.get("insight"),
        "recommendation": llm_json.get("recommendation"),
        "confidence": llm_json.get("confidence")
    }


def process_csv(file_path, limit=10):
    df = pd.read_csv(file_path)

    results = []

    for _, row in df.iterrows():
        result = process_row(row)
        results.append(result)

    return results