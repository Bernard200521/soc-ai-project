import { AppBar, Toolbar, Typography, Chip } from "@mui/material";

export default function Header() {
  return (
    <AppBar position="static">
      <Toolbar>
        <Typography variant="h6" sx={{ flexGrow: 1 }}>
          AI SOC Monitoring Dashboard
        </Typography>
        <Chip label="LoRA-OPT-350M • LIVE" color="success" />
      </Toolbar>
    </AppBar>
  );
}
