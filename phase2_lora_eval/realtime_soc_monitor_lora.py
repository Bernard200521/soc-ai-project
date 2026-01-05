import time
import json
from pathlib import Path
from datetime import datetime
import torch

from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

# =========================
# PATH CONFIGURATION
# =========================
BASE_MODEL = "facebook/opt-350m"
LORA_PATH = r"D:\soc-ai-project\soc-lora-opt-350m"
LOG_FILE = Path("test_logs.txt")
ALERT_FILE = Path("soc_alerts_lora.json")

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# =========================
# LOAD MODEL
# =========================
print(">>> Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)

print(">>> Loading base model...")
base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32
).to(DEVICE)

if Path(LORA_PATH, "adapter_config.json").exists():
    print("✅ LoRA adapter found. Loading LoRA OPT-350M model...")
    model = PeftModel.from_pretrained(base_model, LORA_PATH)
else:
    print("⚠️ LoRA adapter not found. Using base model.")
    model = base_model

model.eval()

# =========================
# ALERT CLASSIFICATION (RULE + LLM HYBRID)
# =========================
def classify_log(log: str):
    log_l = log.lower()

    if "failed ssh" in log_l or "failed login" in log_l:
        return "Brute Force Attack", "Medium", "Block IP and enforce MFA"

    if "c2 server" in log_l:
        return "C2 Communication", "High", "Isolate host and block IOC"

    if "malware" in log_l:
        return "Malware Detection", "High", "Quarantine host and run EDR scan"

    if "powershell" in log_l:
        return "Suspicious Script Execution", "Medium", "Investigate process tree"

    if "ddos" in log_l or "icmp" in log_l:
        return "DDoS Attempt", "High", "Rate-limit traffic and notify ISP"

    return "Suspicious Activity", "Low", "Manual SOC review required"


# =========================
# SAVE ALERT (CRASH SAFE)
# =========================
def save_alert(alert):
    if not ALERT_FILE.exists() or ALERT_FILE.stat().st_size == 0:
        data = []
    else:
        try:
            with open(ALERT_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []

    data.append(alert)

    with open(ALERT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# =========================
# PROCESS SINGLE LOG
# =========================
def process_log(log):
    if not log.strip():
        return  # prevent empty alerts

    print("-" * 70)
    print(f"Processing log: {log}")

    threat, severity, action = classify_log(log)

    alert = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "log": log,
        "threat_type": threat,
        "severity": severity,
        "recommended_action": action
    }

    print("[SOC ALERT]")
    print(json.dumps(alert, indent=4))

    save_alert(alert)


# =========================
# PROCESS EXISTING LOGS
# =========================
def process_existing_logs():
    if not LOG_FILE.exists():
        return

    print(f">>> Processing existing log file: {LOG_FILE}")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            process_log(line.strip())


# =========================
# REAL-TIME FOLLOW
# =========================
def follow(file):
    file.seek(0, 2)  # move to end
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.5)
            continue
        yield line.strip()


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    process_existing_logs()

    print(f">>> Monitoring log file: {LOG_FILE} in real-time...")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for log_line in follow(f):
            process_log(log_line)
