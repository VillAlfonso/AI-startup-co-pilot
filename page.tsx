"use client";

import { useState } from "react";

/* ---------- Types ---------- */

type WebsiteSignals = {
  product_type: string;
  target_user?: string | null;
  messaging_maturity: string;
  implied_technical_complexity: string;
};

type HiringSignals = {
  frontend_roles: number;
  backend_roles: number;
  data_roles: number;
  infra_roles: number;
  product_roles: number;
  notable_patterns: string[];
};

type Finding = {
  title: string;
  evidence: string[];
  implication: string;
  confidence: number;
};

type AnalysisResult = {
  website_signals: WebsiteSignals;
  hiring_signals: HiringSignals;
  judgment: {
    near_term_problems: Finding[];
  };
  explanations?: string[];
};

/* ---------- Component ---------- */

export default function AnalyzePage() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function runAnalysis() {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const res = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });

      if (!res.ok) {
        throw new Error("Analysis failed");
      }

      const data: AnalysisResult = await res.json();
      setResult(data);
    } catch (err: any) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  const findings = result?.judgment?.near_term_problems ?? [];
  const explanations = result?.explanations ?? [];

  return (
    <main className="mx-auto max-w-3xl px-6 py-16 text-neutral-100">
      {/* Header */}
      <h1 className="text-3xl font-semibold">Startup Analysis</h1>
      <p className="mt-2 text-neutral-400">
        Internal engineering assessment. Deterministic. Conservative.
      </p>

      {/* Input */}
      <div className="mt-6 flex gap-3">
        <input
          className="flex-1 rounded-lg bg-white/5 px-4 py-2 text-sm outline-none ring-1 ring-white/10"
          placeholder="https://example.com"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />
        <button
          onClick={runAnalysis}
          disabled={loading || !url}
          className="rounded-lg bg-sky-400 px-4 py-2 text-sm font-semibold text-black disabled:opacity-50"
        >
          {loading ? "Analyzing…" : "Analyze"}
        </button>
      </div>

      {/* Error */}
      {error && (
        <p className="mt-4 text-sm text-red-400">{error}</p>
      )}

      {/* Results */}
      {result && (
        <section className="mt-10 space-y-8">
          {/* Website Signals */}
          <div>
            <h2 className="font-semibold">Website Signals</h2>
            <pre className="mt-2 rounded-lg bg-black/40 p-4 text-xs">
{JSON.stringify(result.website_signals, null, 2)}
            </pre>
          </div>

          {/* Hiring Signals */}
          <div>
            <h2 className="font-semibold">Hiring Signals</h2>
            <pre className="mt-2 rounded-lg bg-black/40 p-4 text-xs">
{JSON.stringify(result.hiring_signals, null, 2)}
            </pre>
          </div>

          {/* Findings */}
          <div>
            <h2 className="font-semibold">Findings</h2>

            {findings.length === 0 ? (
              <p className="mt-2 text-sm text-neutral-400">
                No major near-term risks detected.
              </p>
            ) : (
              <div className="mt-4 space-y-4">
                {findings.map((f, i) => (
                  <div
                    key={i}
                    className="rounded-lg border border-white/10 bg-white/5 p-4"
                  >
                    <div className="flex items-center justify-between">
                      <h3 className="font-medium">{f.title}</h3>
                      <span className="text-xs text-neutral-400">
                        {Math.round(f.confidence * 100)}% confidence
                      </span>
                    </div>

                    <ul className="mt-2 list-disc pl-5 text-sm text-neutral-300">
                      {f.evidence.map((e, j) => (
                        <li key={j}>{e}</li>
                      ))}
                    </ul>

                    <p className="mt-3 text-sm text-neutral-300">
                      {f.implication}
                    </p>

                    {/* Explanation (secondary) */}
                    {explanations[i] && (
                      <div className="mt-4 rounded-md border border-white/10 bg-black/40 p-3">
                        <p className="text-xs uppercase tracking-wide text-neutral-400">
                          Explanation
                        </p>
                        <p className="mt-2 text-sm text-neutral-300 whitespace-pre-line">
                          {explanations[i]}
                        </p>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>
        </section>
      )}
    </main>
  );
}

