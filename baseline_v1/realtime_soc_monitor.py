import json
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# ---------------- CONFIG ----------------
BASE_MODEL = "facebook/opt-350m"
LOG_FILE = "test_logs.txt"
OUTPUT_FILE = "soc_alerts_output.json"
MAX_NEW_TOKENS = 180

# ---------------- LOAD MODEL ----------------
print(">>> Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)

print(">>> Loading base model...")
model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    torch_dtype=torch.float32
)

model.eval()
print(">>> Running BASELINE model (no LoRA)")
print(">>> SOC MODEL READY")

# ---------------- PROMPT ----------------
def build_prompt(log_line: str) -> str:
    return f"""
You are a Security Operations Center (SOC) analyst.

Task:
Analyze the log and return ONLY a valid JSON object.

Constraints:
- threat_type: short and precise
- severity: Low | Medium | High | Critical
- recommended_action: one concrete SOC response
- NO explanations
- NO markdown
- NO extra text

JSON:
{{
  "threat_type": "",
  "severity": "",
  "recommended_action": ""
}}

Log:
"{log_line}"
""".strip()

# ---------------- FALLBACK RULE ENGINE ----------------
def rule_fallback(log: str):
    l = log.lower()

    if "ssh" in l or "failed login" in l:
        return "Brute Force Attack", "Medium", "Block IP and enforce MFA"

    if "malicious ip" in l or "outbound connection" in l:
        return "Malicious Outbound Traffic", "High", "Block destination IP and investigate host"

    if "powershell" in l or "encoded command" in l:
        return "Command and Control", "High", "Terminate process and isolate endpoint"

    if "icmp" in l or "ddos" in l:
        return "DDoS Attack", "High", "Apply rate limiting and firewall controls"

    if "encryption" in l:
        return "Ransomware Activity", "Critical", "Isolate systems and initiate IR procedure"

    if "malware" in l:
        return "Malware Activity", "High", "Quarantine host and run full AV scan"

    if "exfiltration" in l or "ftp" in l:
        return "Data Exfiltration", "High", "Block protocol and monitor outbound traffic"

    if "port scan" in l:
        return "Reconnaissance", "Medium", "Block IP and alert SOC"

    if "sql injection" in l:
        return "Web Application Attack", "High", "Review WAF rules and inspect logs"

    return "Suspicious Activity", "Low", "Monitor and investigate if repeated"

# ---------------- INFERENCE ----------------
def analyze_log(log_line: str):
    prompt = build_prompt(log_line)
    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,
            temperature=0.0
        )

    decoded = tokenizer.decode(output[0], skip_special_tokens=True)

    try:
        start = decoded.index("{")
        end = decoded.rindex("}") + 1
        data = json.loads(decoded[start:end])

        threat = data.get("threat_type", "").strip()
        severity = data.get("severity", "").strip()
        action = data.get("recommended_action", "").strip()

        if threat == "" or severity not in ["Low", "Medium", "High", "Critical"] or action == "":
            raise ValueError

        return threat, severity, action

    except Exception:
        return rule_fallback(log_line)

# ---------------- MAIN ----------------
alerts = []

print(f">>> Processing log file: {LOG_FILE}")

with open(LOG_FILE, "r", encoding="utf-8") as f:
    logs = [l.strip() for l in f if l.strip()]

for log in logs:
    threat, severity, action = analyze_log(log)

    alert = {
        "log": log,
        "threat_type": threat,
        "severity": severity,
        "recommended_action": action
    }

    alerts.append(alert)

    print("\n[SOC ALERT]")
    print(json.dumps(alert, indent=2))
    print("-" * 70)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(alerts, f, indent=2)

print(f"\n>>> SOC alerts saved to {OUTPUT_FILE}")
