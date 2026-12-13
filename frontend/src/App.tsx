import { useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { runWorkflow } from "./api";
import type { RunResult } from "./api";

function App() {
  const [task, setTask] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<RunResult | null>(null);

  async function handleRun() {
    if (!task.trim() || loading) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      setResult(await runWorkflow(task.trim()));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  const approved = result?.review.startsWith("VERDICT: APPROVED");

  return (
    <div className="mx-auto max-w-4xl p-6">
      <h1 className="mb-1 text-3xl font-bold">AgentFlow AI</h1>
      <p className="mb-6 text-gray-500">
        Planner, Researcher, Analyst, Writer and Reviewer agents working together.
      </p>

      <textarea
        className="w-full rounded border border-gray-300 p-3"
        rows={3}
        placeholder="Describe a task, e.g. Give a short overview of remote work benefits"
        value={task}
        onChange={(e) => setTask(e.target.value)}
        disabled={loading}
      />
      <button
        className="mt-3 rounded bg-blue-600 px-5 py-2 text-white disabled:opacity-50"
        onClick={handleRun}
        disabled={loading || !task.trim()}
      >
        {loading ? "Agents working... (1-3 min)" : "Run workflow"}
      </button>

      {error && (
        <div className="mt-4 rounded border border-red-300 bg-red-50 p-3 text-red-700">
          {error}
        </div>
      )}

      {result && (
        <div className="mt-6 space-y-6">
          <section>
            <h2 className="mb-2 text-xl font-semibold">Plan</h2>
            <ol className="list-decimal pl-6">
              {result.plan.map((step, i) => (
                <li key={i}>{step}</li>
              ))}
            </ol>
          </section>

          <section>
            <h2 className="mb-2 text-xl font-semibold">Report</h2>
            <div className="rounded border border-gray-200 p-4 [&_h2]:mt-3 [&_h2]:text-lg [&_h2]:font-bold [&_table]:my-3 [&_table]:border-collapse [&_td]:border [&_td]:p-2 [&_th]:border [&_th]:p-2 [&_th]:bg-gray-100">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>{result.report}</ReactMarkdown>
            </div>
          </section>

          <section>
            <h2 className="mb-2 text-xl font-semibold">Review</h2>
            <span
              className={`rounded px-2 py-1 text-sm font-semibold ${
                approved ? "bg-green-100 text-green-800" : "bg-yellow-100 text-yellow-800"
              }`}
            >
              {approved ? "APPROVED" : "NEEDS REVISION"}
            </span>
            <pre className="mt-2 whitespace-pre-wrap text-sm text-gray-700">{result.review}</pre>
          </section>

          <section>
            <h2 className="mb-2 text-xl font-semibold">Logs</h2>
            <ul className="list-disc pl-6 text-sm text-gray-600">
              {result.logs.map((log, i) => (
                <li key={i}>{log}</li>
              ))}
            </ul>
          </section>
        </div>
      )}
    </div>
  );
}

export default App;