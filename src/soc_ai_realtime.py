import time
import json
import subprocess
import re
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

LOG_FOLDER = "logs"
REPORT_FILE = "analysis_report.json"

print("🛡️ Real-Time SOC AI Assistant Started")
print("👀 Monitoring logs folder for changes...\n")

def analyze_log(log):
    prompt = f"""
You are a SOC Analyst.

Rules:
- Failed login → Suspicious
- Multiple failed logins → High risk
- Successful login → Normal
- Port scan → Suspicious
- Output ONLY JSON

Format:
{{
  "classification": "",
  "risk": "",
  "suggested_action": ""
}}

Log: "{log}"
"""

    try:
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
        return json.loads(result.stdout)
    except:
        return {
            "classification": "Suspicious",
            "risk": "Medium",
            "suggested_action": "Manual review required"
        }

class LogHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.src_path.endswith(".txt"):
            return

        with open(event.src_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            last_log = lines[-1].strip()

        ip_match = re.search(r"(\d+\.\d+\.\d+\.\d+)", last_log)
        ip = ip_match.group(1) if ip_match else "Unknown"

        analysis = analyze_log(last_log)

        entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "file": event.src_path.split("\\")[-1],
            "log": last_log,
            "ip": ip,
            "analysis": analysis
        }

        print("🚨 NEW LOG DETECTED")
        print(f"📄 File: {entry['file']}")
        print(f"🔹 Log: {last_log}")
        print("🤖 AI Analysis:")
        print(json.dumps(analysis, indent=4))
        print("-" * 60)

        try:
            with open(REPORT_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except:
            data = []

        data.append(entry)

        with open(REPORT_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

observer = Observer()
observer.schedule(LogHandler(), LOG_FOLDER, recursive=False)
observer.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()
