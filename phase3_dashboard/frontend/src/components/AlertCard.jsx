import { Card, CardContent, Typography, Chip, Button, Box } from "@mui/material";

const colors = {
  HIGH: "error",
  MEDIUM: "warning",
  LOW: "success"
};

export default function AlertCard({ alert, onOpen }) {
  return (
    <Card sx={{ mb: 2, boxShadow: 4 }}>
      <CardContent>
        <Box display="flex" justifyContent="space-between">
          <Typography variant="h6">{alert.title}</Typography>
          <Chip label={alert.severity} color={colors[alert.severity]} />
        </Box>

        <Typography variant="body2" sx={{ mt: 1 }}>
          {alert.log}
        </Typography>

        <Typography variant="caption" color="text.secondary">
          {new Date(alert.timestamp).toLocaleString()}
        </Typography>

        <Box sx={{ mt: 1 }}>
          <Button size="small">Acknowledge</Button>
          <Button size="small" onClick={() => onOpen(alert)}>
            View Details
          </Button>
        </Box>
      </CardContent>
    </Card>
  );
}
