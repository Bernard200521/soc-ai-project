import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer
} from "recharts";
import { Card, CardContent, Typography } from "@mui/material";

const COLORS = {
  HIGH: "#f44336",    // Red
  MEDIUM: "#ff9800",  // Orange
  LOW: "#4caf50"      // Green
};

export default function SeverityChart({ alerts }) {
  const data = [
    { name: "High", value: alerts.filter(a => a.severity === "HIGH").length },
    { name: "Medium", value: alerts.filter(a => a.severity === "MEDIUM").length },
    { name: "Low", value: alerts.filter(a => a.severity === "LOW").length }
  ];

  return (
    <Card sx={{ mt: 3 }}>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Severity Distribution
        </Typography>

        <ResponsiveContainer width="100%" height={250}>
          <PieChart>
            <Pie
              data={data}
              dataKey="value"
              nameKey="name"
              cx="50%"
              cy="50%"
              outerRadius={80}
              label
            >
              {data.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={COLORS[entry.name.toUpperCase()]}
                />
              ))}
            </Pie>

            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
}
