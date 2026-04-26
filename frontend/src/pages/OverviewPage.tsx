import { useEffect, useState } from "react";
import { Alert, Box, Card, CardContent, Chip, Grid, LinearProgress, Stack, Typography } from "@mui/material";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { api } from "../services/api";
import type { OverviewResponse, WorkforceRow } from "../types";

function MetricCard({ label, value, helper }: { label: string; value: string; helper: string }) {
  return (
    <Card className="metric-card">
      <CardContent>
        <Typography className="metric-label">{label}</Typography>
        <Typography className="metric-value">{value}</Typography>
        <Typography className="metric-helper">{helper}</Typography>
      </CardContent>
    </Card>
  );
}

function RiskChip({ row }: { row: WorkforceRow }) {
  return <Chip size="small" className={`risk-chip risk-${row.risk_level}`} label={`${row.risk_level} risk`} />;
}

export default function OverviewPage() {
  const [data, setData] = useState<OverviewResponse | null>(null);
  const [rows, setRows] = useState<WorkforceRow[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([api.overview(), api.workforcePlanning()])
      .then(([overview, workforce]) => {
        setData(overview);
        setRows(workforce);
      })
      .catch((err: Error) => setError(err.message));
  }, []);

  if (error) {
    return <Alert severity="error">Backend API is unavailable: {error}</Alert>;
  }

  if (!data) {
    return <LinearProgress />;
  }

  const metrics = data.metrics;
  return (
    <Stack spacing={3}>
      <Grid container spacing={2}>
        <Grid item xs={12} sm={6} lg={3}>
          <MetricCard label="Forecast" value={metrics.forecast_total.toLocaleString()} helper="Synthetic contacts" />
        </Grid>
        <Grid item xs={12} sm={6} lg={3}>
          <MetricCard label="Human demand" value={metrics.human_demand.toLocaleString()} helper="After automation" />
        </Grid>
        <Grid item xs={12} sm={6} lg={3}>
          <MetricCard label="Net capacity" value={metrics.net_over_under_hc.toFixed(1)} helper="FTE over or under" />
        </Grid>
        <Grid item xs={12} sm={6} lg={3}>
          <MetricCard label="Risk items" value={String(metrics.high_risk_rows)} helper="High-risk rows" />
        </Grid>
      </Grid>

      <Grid container spacing={2}>
        <Grid item xs={12} lg={7}>
          <Card className="panel">
            <CardContent>
              <Typography variant="h2">Staffing Risk by Team</Typography>
              <Box className="chart-box">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={rows}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} />
                    <XAxis dataKey="team" tick={{ fontSize: 12 }} />
                    <YAxis />
                    <Tooltip />
                    <Bar dataKey="risk_score" fill="#155e63" name="Risk score" radius={[4, 4, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </Box>
            </CardContent>
          </Card>
        </Grid>
        <Grid item xs={12} lg={5}>
          <Card className="panel">
            <CardContent>
              <Typography variant="h2">Top Planning Actions</Typography>
              <Stack spacing={1.5} className="risk-list">
                {data.top_risks.map((row) => (
                  <Box key={`${row.month}-${row.team}-${row.region}`} className="risk-row">
                    <Box>
                      <Typography className="row-title">{row.team}</Typography>
                      <Typography className="row-subtitle">
                        {row.month} | {row.region} | {row.brand}
                      </Typography>
                    </Box>
                    <RiskChip row={row} />
                    <Typography className="row-note">{row.recommendation_text}</Typography>
                  </Box>
                ))}
              </Stack>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Stack>
  );
}
