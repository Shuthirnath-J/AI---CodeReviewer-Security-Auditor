import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

const severities = ["critical", "high", "medium", "low", "info"];

function escapeText(value) { return String(value ?? ""); }

function Finding({ finding }) {
  return <article className="finding">
    <span className={`pill ${finding.severity}`}>{escapeText(finding.severity)}</span>
    <span className="meta"> {escapeText(finding.category)} · {escapeText(finding.location || "location not inferred")}</span>
    <h3>{escapeText(finding.id)} — {escapeText(finding.title)}</h3>
    <p>{escapeText(finding.description)}</p>
    {finding.evidence && <p className="meta">Evidence: {escapeText(finding.evidence)}</p>}
    <p><strong>Fix:</strong> {escapeText(finding.recommendation)}</p>
  </article>;
}

function Report({ report, onPdf }) {
  const findings = severities.flatMap(severity => report.findings.filter(finding => finding.severity === severity));
  return <>
    <div className="score"><div><div className="meta">Risk score</div><strong>{report.riskScore}</strong></div><div className="summary">{escapeText(report.summary)}</div></div>
    <button type="button" onClick={onPdf}>Download PDF report</button>
    {report.fileCount && <div className="hint">{report.fileCount} source/config files reviewed; {report.skippedCount || 0} excluded entries skipped.</div>}
    {report.localSecretScan?.length > 0 && <div className="finding"><span className="pill critical">local scan</span><h3>Possible secret material detected</h3><p>Remove or rotate {report.localSecretScan.length} possible credential pattern(s).</p></div>}
    {findings.length ? findings.map(finding => <Finding key={finding.id} finding={finding} />) : <p>No evidence-based findings were returned.</p>}
  </>;
}

function App() {
  const [code, setCode] = useState("");
  const [language, setLanguage] = useState("Auto-detect");
  const [focus, setFocus] = useState("Full audit");
  const [zip, setZip] = useState(null);
  const [report, setReport] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function review(url, options) {
    setBusy(true); setError(""); setReport(null);
    try {
      const response = await fetch(url, options);
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Review failed.");
      setReport(data);
    } catch (caught) { setError(caught.message); } finally { setBusy(false); }
  }

  function reviewCode(event) {
    event.preventDefault();
    review("/api/review", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ code, language, focus }) });
  }

  function reviewZip() {
    if (!zip) return setError("Choose a ZIP file first.");
    const form = new FormData(); form.append("project", zip); form.append("language", language); form.append("focus", focus);
    review("/api/review-zip", { method: "POST", body: form });
  }

  async function downloadPdf() {
    const response = await fetch("/api/report.pdf", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ report, metadata: { source: report.fileCount ? "ZIP project" : "pasted code", fileCount: report.fileCount, skippedCount: report.skippedCount } }) });
    if (!response.ok) return setError("Could not create the PDF report.");
    const blob = await response.blob(); const link = document.createElement("a"); link.href = URL.createObjectURL(blob); link.download = "codesentinel-audit-report.pdf"; link.click(); URL.revokeObjectURL(link.href);
  }

  return <main>
    <header><div><div className="tag">CodeSentinel</div><h1>AI code review, built for production.</h1><p className="sub">Find security vulnerabilities, bugs, performance risks, and maintainability issues before they reach your users.</p></div></header>
    <section className="grid">
      <div className="card"><form onSubmit={reviewCode}>
        <div className="row"><div><label>Language</label><select value={language} onChange={e => setLanguage(e.target.value)}><option>Auto-detect</option><option>JavaScript / TypeScript</option><option>Python</option><option>Java</option><option>Go</option><option>PHP</option><option>C#</option><option>Ruby</option></select></div><div><label>Primary focus</label><select value={focus} onChange={e => setFocus(e.target.value)}><option>Full audit</option><option>Security</option><option>Bug finding</option><option>Performance</option><option>Maintainability</option><option>Dependencies and versions</option></select></div></div>
        <label>Paste source code</label><textarea value={code} onChange={e => setCode(e.target.value)} spellCheck="false" placeholder="Paste a file or focused code path here..." />
        <div className="hint">Code is sent to Gemini only when you click Review. Avoid submitting production secrets or personal data.</div>
        <button disabled={busy} type="submit">{busy ? "Reviewing..." : "Review pasted code"}</button>
        <hr /><label>Or upload a project ZIP</label><input type="file" accept=".zip" onChange={e => setZip(e.target.files?.[0] || null)} /><div className="hint">Maximum 50 MB. Dependency/build folders such as node_modules, vendor, .git, .venv, dist, and build are excluded.</div><button disabled={busy} type="button" className="secondary" onClick={reviewZip}>Review ZIP project</button>
        {error && <div className="error">{error}</div>}
      </form></div>
      <div className="card results">{busy ? <div className="empty">Analyzing security, versions, dependencies, correctness, performance, and maintainability...</div> : report ? <Report report={report} onPdf={downloadPdf} /> : <div className="empty"><div><div className="symbol">⌁</div><h2>Your audit report will appear here</h2><p>Paste code or upload a ZIP project to begin.</p></div></div>}</div>
    </section>
  </main>;
}

createRoot(document.getElementById("root")).render(<App />);
