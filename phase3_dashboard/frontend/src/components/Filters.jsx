import { TextField, MenuItem, Grid } from "@mui/material";

export default function Filters({ severity, setSeverity, search, setSearch }) {
  return (
    <Grid container spacing={2} sx={{ mb: 2 }}>
      <Grid item xs={4}>
        <TextField
          select
          fullWidth
          label="Severity"
          value={severity}
          onChange={(e) => setSeverity(e.target.value)}
        >
          <MenuItem value="ALL">All</MenuItem>
          <MenuItem value="HIGH">High</MenuItem>
          <MenuItem value="MEDIUM">Medium</MenuItem>
          <MenuItem value="LOW">Low</MenuItem>
        </TextField>
      </Grid>
      <Grid item xs={8}>
        <TextField
          fullWidth
          label="Search Logs"
          placeholder="SSH, malware, PowerShell"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </Grid>
    </Grid>
  );
}
