import { Grid, Card, CardContent, Typography } from "@mui/material";

export default function SummaryCards({ alerts }) {
  const count = (sev) => alerts.filter(a => a.severity === sev).length;

  return (
    <Grid container spacing={2} sx={{ mb: 2 }}>
      {[
        ["Total Alerts", alerts.length],
        ["High", count("HIGH")],
        ["Medium", count("MEDIUM")],
        ["Low", count("LOW")]
      ].map(([label, value]) => (
        <Grid item xs={3} key={label}>
          <Card>
            <CardContent>
              <Typography variant="body2">{label}</Typography>
              <Typography variant="h4">{value}</Typography>
            </CardContent>
          </Card>
        </Grid>
      ))}
    </Grid>
  );
}
