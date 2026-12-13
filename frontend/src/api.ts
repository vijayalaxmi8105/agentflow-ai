export interface RunResult {
  plan: string[];
  report: string;
  review: string;
  logs: string[];
}

const API_URL = "http://localhost:8000";

export async function runWorkflow(task: string): Promise<RunResult> {
  const response = await fetch(`${API_URL}/api/run`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ task }),
  });

  if (!response.ok) {
    const text = await response.text();
    throw new Error(`Request failed (${response.status}): ${text}`);
  }

  return response.json();
}