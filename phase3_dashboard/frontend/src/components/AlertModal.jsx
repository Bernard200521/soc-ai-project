import { Modal, Box, Typography } from "@mui/material";

export default function AlertModal({ alert, onClose }) {
  if (!alert) return null;

  return (
    <Modal open={!!alert} onClose={onClose}>
      <Box sx={{ p: 3, bgcolor: "background.paper", width: 500, mx: "auto", mt: "10%" }}>
        <Typography variant="h6">{alert.title}</Typography>
        <Typography><b>Log:</b> {alert.log}</Typography>
        <Typography><b>AI Reasoning:</b> {alert.reasoning}</Typography>
        <Typography><b>Recommended Action:</b> {alert.action}</Typography>
      </Box>
    </Modal>
  );
}
