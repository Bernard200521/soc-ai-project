const express = require("express");
const fs = require("fs");
const path = require("path");
const cors = require("cors");

const app = express();
const PORT = 5000;

// Enable CORS for React frontend
app.use(cors());

// 🔑 ABSOLUTE PATH TO SOC ALERT FILE (VERY IMPORTANT)
const ALERTS_FILE = path.resolve(
  "D:/soc-ai-project/phase2_lora_eval/soc_alerts_lora.json"
);

// Health check
app.get("/", (req, res) => {
  res.send("✅ SOC Backend API is running");
});

// 🔥 Main Alerts API
app.get("/alerts", (req, res) => {
  try {
    // If file doesn't exist
    if (!fs.existsSync(ALERTS_FILE)) {
      console.warn("⚠️ soc_alerts_lora.json not found");
      return res.json([]);
    }

    const data = fs.readFileSync(ALERTS_FILE, "utf-8").trim();

    // If file is empty
    if (!data) {
      console.warn("⚠️ soc_alerts_lora.json is empty");
      return res.json([]);
    }

    const alerts = JSON.parse(data);
    res.json(alerts);
  } catch (err) {
    console.error("❌ Error reading alerts file:", err.message);
    res.status(500).json({ error: "Failed to load SOC alerts" });
  }
});

// Start server
app.listen(PORT, () => {
  console.log(`✅ Backend running at http://localhost:${PORT}`);
  console.log(`📂 Reading alerts from: ${ALERTS_FILE}`);
});
