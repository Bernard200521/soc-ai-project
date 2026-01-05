import json

INPUT_FILE = "analysis_report.json"
OUTPUT_FILE = "soc_lora_dataset.jsonl"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for entry in data:
        log_text = entry["log"]
        analysis = entry["analysis"]

        example = {
            "instruction": "Analyze the security log and provide threat classification, risk level, and SOC action.",
            "input": log_text,
            "output": {
                "classification": analysis.get("classification", "Unknown"),
                "risk": analysis.get("risk", "Unknown"),
                "action": analysis.get("suggested_action", "Manual review")
            }
        }

        out.write(json.dumps(example) + "\n")

print("✅ LoRA dataset created:", OUTPUT_FILE)
