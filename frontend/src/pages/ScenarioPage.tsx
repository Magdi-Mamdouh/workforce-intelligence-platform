import { useEffect, useState } from "react";
import { Alert, Box, Button, Card, CardContent, Chip, Grid, LinearProgress, Stack, Typography } from "@mui/material";
import PlayArrowOutlinedIcon from "@mui/icons-material/PlayArrowOutlined";
import { api } from "../services/api";
import type { Scenario, ScenarioResult } from "../types";

export default function ScenarioPage() {
  const [scenarios, setScenarios] = useState<Scenario[]>([]);
  const [result, setResult] = useState<ScenarioResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    api
      .scenarios()
      .then(setScenarios)
      .catch((err: Error) => setError(err.message));
  }, []);

  const runBaseline = async () => {
    setLoading(true);
    setError(null);
    try {
      setResult(await api.computeScenario("baseline"));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Scenario compute failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Stack spacing={3}>
      {error && <Alert severity="error">{error}</Alert>}
      <Card className="panel">
        <CardContent className="scenario-header">
          <Box>
            <Typography variant="h2">Scenario Simulator</Typography>
            <Typography className="panel-copy">Run the baseline synthetic plan and inspect the computed staffing impact.</Typography>
          </Box>
          <Button variant="contained" startIcon={<PlayArrowOutlinedIcon />} onClick={runBaseline} disabled={loading}>
            Run Baseline
          </Button>
        </CardContent>
      </Card>
      {loading && <LinearProgress />}
      <Grid container spacing={2}>
        {scenarios.map((scenario) => (
          <Grid item xs={12} md={4} key={scenario.id}>
            <Card className="scenario-card">
              <CardContent>
                <Stack direction="row" justifyContent="space-between" alignItems="center">
                  <Typography className="row-title">{scenario.name}</Typography>
                  <Chip size="small" label={scenario.status} />
                </Stack>
                <Typography className="row-subtitle">{scenario.base_model_type}</Typography>
                <Typography className="metric-helper">{scenario.overrides.length} override rules</Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
      {result && (
        <Grid container spacing={2}>
          <Grid item xs={12} md={3}>
            <Card className="metric-card">
              <CardContent>
                <Typography className="metric-label">Forecast</Typography>
                <Typography className="metric-value">{result.summary.total_forecast.toLocaleString()}</Typography>
                <Typography className="metric-helper">Scenario contacts</Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card className="metric-card">
              <CardContent>
                <Typography className="metric-label">Human demand</Typography>
                <Typography className="metric-value">{result.summary.total_human_demand.toLocaleString()}</Typography>
                <Typography className="metric-helper">After automation</Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card className="metric-card">
              <CardContent>
                <Typography className="metric-label">Net capacity</Typography>
                <Typography className="metric-value">{result.summary.net_over_under_hc.toFixed(1)}</Typography>
                <Typography className="metric-helper">FTE over or under</Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={3}>
            <Card className="metric-card">
              <CardContent>
                <Typography className="metric-label">Average risk</Typography>
                <Typography className="metric-value">{result.summary.average_risk_score.toFixed(1)}</Typography>
                <Typography className="metric-helper">{result.duration_ms} ms compute</Typography>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      )}
    </Stack>
  );
}
