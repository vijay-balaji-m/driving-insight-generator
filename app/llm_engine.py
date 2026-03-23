import ollama

def generate_insight(row, analysis):
    prompt = f"""
You are an ADAS expert.

Strict Rules:
- Respond ONLY in valid JSON
- No extra text
- Keep it concise

Vehicle Data:
Speed: {row["speed"]} km/h
TTC: {row["ttc"]} seconds
Brake Force: {row["brake_force"]}
Weather: {row["weather"]}

Risk Level: {analysis["risk_level"]}
Factors: {", ".join(analysis["factors"])}

Output:
{{
  "insight": "",
  "recommendation": "",
  "confidence": ""
}}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}],
        format="json"
    )

    return response["message"]["content"]