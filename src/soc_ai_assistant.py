import subprocess
import json
import glob
from datetime import datetime
import re

# Folder containing log files
log_folder = "logs"

print("🛡️ Injection-Resilient SOC AI Assistant Started\n")

# Function to analyze a log entry using local LLM
def analyze_log_with_llm(log):
    prompt = f"""
You are a SOC Analyst Assistant.

Rules:
- Failed login attempts → Suspicious.
- Multiple failed logins → High-Risk Suspicious.
- Successful logins without unusual activity → Normal.
- Port scans → Suspicious.
- Only mark Malicious if there is clear evidence.

Return your analysis strictly in JSON format with the following keys:
{{
    "classification": "Normal/Suspicious/Malicious",
    "risk": "Low/Medium/High",
    "suggested_action": "Action text here"
}}

Log to analyze: "{log}"
Do not add any extra text outside JSON.
"""

    try:
        # Use CLI version of Ollama (not the GUI)
        result = subprocess.run(
            [
                r"C:\Users\wilso\AppData\Local\Programs\Ollama\ollama.exe",
                "run",
                "mistral",
                "--prompt",
                prompt
            ],
            capture_output=True,
            text=True,
            timeout=60
        )
        output = result.stdout.strip()
        try:
            parsed = json.loads(output)
        except json.JSONDecodeError:
            parsed = fallback_analysis(log)
        return parsed
    except Exception as e:
        return {"error": str(e)}

# Fallback manual risk scoring
def fallback_analysis(log):
    log_lower = log.lower()
    classification = "Normal"
    risk = "Low"
    suggested_action = "No action required."

    if "failed" in log_lower and "multiple" in log_lower:
        classification = "Suspicious"
        risk = "High"
        suggested_action = "Investigate repeated failed login attempts, enforce account lockout, enable MFA."
    elif "failed" in log_lower:
        classification = "Suspicious"
        risk = "Medium"
        suggested_action = "Monitor IP for further failed login attempts, consider MFA."
    elif "port scan" in log_lower or "scan detected" in log_lower:
        classification = "Suspicious"
        risk = "Medium"
        suggested_action = "Investigate source IP, block if suspicious, check firewall rules."
    elif "malware" in log_lower:
        classification = "Malicious"
        risk = "High"
        suggested_action = "Immediate investigation, isolate affected system, follow incident response plan."

    return {
        "classification": classification,
        "risk": risk,
        "suggested_action": suggested_action
    }

# Read all log files in the folder
log_files = glob.glob(f"{log_folder}/*.txt")
results = []

for file_path in log_files:
    filename = file_path.split("\\")[-1]  # Extract file name
    with open(file_path, "r", encoding="utf-8") as f:
        logs = f.readlines()

    for log in logs:
        log = log.strip()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Extract IP address
        ip_match = re.search(r"(\d+\.\d+\.\d+\.\d+)", log)
        ip = ip_match.group(1) if ip_match else "Unknown"

        print(f"📄 File: {filename}")
        print(f"🔹 Log: {log}")

        ai_result = analyze_log_with_llm(log)
        ai_result["ip"] = ip

        results.append({
            "timestamp": timestamp,
            "file": filename,
            "log": log,
            "analysis": ai_result
        })

        print("🤖 AI Analysis (Structured):")
        print(json.dumps(ai_result, indent=4))
        print("----------------------------------------------------------------------")

# Save all results to JSON
with open("analysis_report.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\n✅ Analysis Complete. Results saved in 'analysis_report.json'.")
