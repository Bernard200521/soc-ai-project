import { createTheme } from "@mui/material";

const darkSocTheme = createTheme({
  palette: {
    mode: "dark",
    background: {
      default: "#0e1117",
      paper: "#161b22"
    }
  },
  shape: {
    borderRadius: 12
  }
});

export default darkSocTheme;
