import json
from sklearn.metrics import classification_report

# Paths
PRED_FILE = "../phase2_lora_eval/soc_alerts_lora.json"
GT_FILE = "ground_truth.json"
OUT_FILE = "metrics_output.json"

# Helper: normalize strings for matching
def normalize(text):
    return text.strip().lower()

# Load predictions
with open(PRED_FILE, "r", encoding="utf-8") as f:
    predictions = json.load(f)

# Load ground truth
with open(GT_FILE, "r", encoding="utf-8") as f:
    truth = json.load(f)

# Match predictions to ground truth
y_true = []
y_pred = []

pred_map = {normalize(p["log"]): p["threat_type"] for p in predictions}

for gt in truth:
    key = normalize(gt["log"])
    if key in pred_map:
        y_true.append(gt["threat_type"])
        y_pred.append(pred_map[key])

if not y_true:
    raise ValueError("❌ No matching logs found between ground truth and predictions")

# Compute metrics
report = classification_report(
    y_true, y_pred, output_dict=True, zero_division=0
)

# Save results
with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(report, f, indent=4)

print("✅ Evaluation completed successfully")
print(f"📊 Metrics saved to {OUT_FILE}")
