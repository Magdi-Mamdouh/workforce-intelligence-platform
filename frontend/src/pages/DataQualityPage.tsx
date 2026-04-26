import { useEffect, useState } from "react";
import { Alert, Card, CardContent, Chip, LinearProgress, Stack, Typography } from "@mui/material";
import { api } from "../services/api";
import type { QualityIssue } from "../types";

export default function DataQualityPage() {
  const [issues, setIssues] = useState<QualityIssue[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    api
      .qualityIssues()
      .then((items) => {
        setIssues(items);
        setLoaded(true);
      })
      .catch((err: Error) => setError(err.message));
  }, []);

  if (error) {
    return <Alert severity="error">Could not load synthetic quality issues: {error}</Alert>;
  }
  if (!loaded) {
    return <LinearProgress />;
  }

  return (
    <Stack spacing={2}>
      {issues.map((issue) => (
        <Card className="panel" key={issue.issue_id}>
          <CardContent>
            <Stack direction="row" justifyContent="space-between" gap={2} className="quality-title">
              <div>
                <Typography className="row-title">{issue.entity}</Typography>
                <Typography className="row-subtitle">
                  {issue.issue_id} | {issue.issue_type} | {issue.month ?? "not month-specific"}
                </Typography>
              </div>
              <Chip size="small" className={`risk-chip risk-${issue.severity}`} label={issue.severity} />
            </Stack>
            <Typography className="panel-copy">{issue.description}</Typography>
            <Typography className="row-note">{issue.recommended_action}</Typography>
          </CardContent>
        </Card>
      ))}
    </Stack>
  );
}
