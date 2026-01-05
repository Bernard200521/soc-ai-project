import { ThemeProvider, CssBaseline, Container } from "@mui/material";
import { useEffect, useState } from "react";

import darkSocTheme from "./theme";
import Header from "./components/Header";
import SummaryCards from "./components/SummaryCards";
import SeverityChart from "./components/SeverityChart";
import Filters from "./components/Filters";
import AlertCard from "./components/AlertCard";
import AlertModal from "./components/AlertModal";

export default function App() {
  const [alerts, setAlerts] = useState([]); // start empty
  const [severity, setSeverity] = useState("ALL");
  const [search, setSearch] = useState("");
  const [selectedAlert, setSelectedAlert] = useState(null);
  const [lastUpdated, setLastUpdated] = useState(new Date());

  // 🔁 AUTO-GENERATE ALERTS
  useEffect(() => {
    const interval = setInterval(() => {
      setAlerts((prev) => [
        {
          id: prev.length + 1,
          title: [
            "Suspicious SSH Login",
            "PowerShell Execution",
            "Malware Detected",
            "Port Scanning Activity",
            "Unauthorized Root Access"
          ][Math.floor(Math.random() * 5)],
          severity: ["HIGH", "MEDIUM", "LOW"][Math.floor(Math.random() * 3)],
          log: [
            "Multiple failed SSH login attempts detected",
            "Encoded PowerShell command execution observed",
            "Suspicious binary executed from /tmp directory",
            "Port scan detected from external IP",
            "Unauthorized root login attempt from unknown IP"
          ][Math.floor(Math.random() * 5)],
          reasoning: "Generated for real-time SOC simulation",
          action: "Review alert and take appropriate action",
          timestamp: new Date().toISOString(),
          status: "NEW"
        },
        ...prev
      ]);
      setLastUpdated(new Date());
    }, 5000); // every 5 seconds

    return () => clearInterval(interval);
  }, []);

  // 🔍 FILTER & SORT ALERTS
  const filteredAlerts = alerts
    .filter(a => severity === "ALL" || a.severity === severity)
    .filter(
      a =>
        a.title.toLowerCase().includes(search.toLowerCase()) ||
        a.log.toLowerCase().includes(search.toLowerCase())
    )
    .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));

  return (
    <ThemeProvider theme={darkSocTheme}>
      <CssBaseline />
      <Header />

      <Container maxWidth="lg" sx={{ mt: 3, mb: 4 }}>
        <SummaryCards alerts={alerts} />
        <SeverityChart alerts={alerts} />
        <Filters
          severity={severity}
          setSeverity={setSeverity}
          search={search}
          setSearch={setSearch}
        />

        <p style={{ color: "#9da7b1", fontSize: "0.85rem" }}>
          Last updated: {lastUpdated.toLocaleTimeString()}
        </p>

        {filteredAlerts.map(alert => (
          <AlertCard key={alert.id} alert={alert} onOpen={setSelectedAlert} />
        ))}

        <AlertModal alert={selectedAlert} onClose={() => setSelectedAlert(null)} />
      </Container>
    </ThemeProvider>
  );
}
