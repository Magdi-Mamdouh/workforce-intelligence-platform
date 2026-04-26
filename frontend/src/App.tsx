import { useMemo, useState } from "react";
import { AppBar, Box, Button, Container, CssBaseline, ThemeProvider, Toolbar, Typography, createTheme } from "@mui/material";
import AssessmentOutlinedIcon from "@mui/icons-material/AssessmentOutlined";
import RuleOutlinedIcon from "@mui/icons-material/RuleOutlined";
import TuneOutlinedIcon from "@mui/icons-material/TuneOutlined";
import OverviewPage from "./pages/OverviewPage";
import ScenarioPage from "./pages/ScenarioPage";
import DataQualityPage from "./pages/DataQualityPage";

type ViewName = "overview" | "scenario" | "quality";

const views: Array<{ id: ViewName; label: string; icon: JSX.Element }> = [
  { id: "overview", label: "Plan", icon: <AssessmentOutlinedIcon fontSize="small" /> },
  { id: "scenario", label: "Scenario", icon: <TuneOutlinedIcon fontSize="small" /> },
  { id: "quality", label: "Quality", icon: <RuleOutlinedIcon fontSize="small" /> },
];

export default function App() {
  const [view, setView] = useState<ViewName>("overview");
  const theme = useMemo(
    () =>
      createTheme({
        palette: {
          mode: "light",
          primary: { main: "#155e63" },
          secondary: { main: "#b45309" },
          background: { default: "#f6f7f4", paper: "#ffffff" },
          error: { main: "#b91c1c" },
          warning: { main: "#b7791f" },
          success: { main: "#15803d" },
        },
        shape: { borderRadius: 8 },
        typography: {
          fontFamily: '"Inter", "Segoe UI", Arial, sans-serif',
          h1: { fontSize: "1.7rem", fontWeight: 700 },
          h2: { fontSize: "1.15rem", fontWeight: 700 },
          button: { textTransform: "none", fontWeight: 700 },
        },
      }),
    [],
  );

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box className="app-shell">
        <AppBar position="sticky" color="inherit" elevation={0} className="topbar">
          <Toolbar className="toolbar">
            <Box>
              <Typography variant="h1">Workforce Intelligence Platform</Typography>
              <Typography className="subtitle">Synthetic demand, capacity, automation, and risk planning</Typography>
            </Box>
            <Box className="nav-buttons" role="navigation" aria-label="Primary views">
              {views.map((item) => (
                <Button
                  key={item.id}
                  size="small"
                  variant={view === item.id ? "contained" : "outlined"}
                  startIcon={item.icon}
                  onClick={() => setView(item.id)}
                >
                  {item.label}
                </Button>
              ))}
            </Box>
          </Toolbar>
        </AppBar>
        <Container maxWidth="xl" className="page-container">
          {view === "overview" && <OverviewPage />}
          {view === "scenario" && <ScenarioPage />}
          {view === "quality" && <DataQualityPage />}
        </Container>
      </Box>
    </ThemeProvider>
  );
}
