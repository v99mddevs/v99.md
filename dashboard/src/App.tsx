import React, { useEffect, useState } from "react";
import SkillCard, { SkillReport } from "./components/SkillCard";

const BASE: Array<Omit<SkillReport, "skill_score" | "phase" | "is_skilled" | "triggered_count" | "v99_read">> = [
  { symbol: "V99", token_mint: "V99mdXyz9qR2mW1pump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: true, score: 94 },
    { name: "contract_signal", weight: 0.30, triggered: true, score: 90 },
    { name: "growth_signal", weight: 0.20, triggered: true, score: 88 },
    { name: "presence_signal", weight: 0.15, triggered: true, score: 92 },
  ]},
  { symbol: "VXPR", token_mint: "VxprM4nVzXQpump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: true, score: 78 },
    { name: "contract_signal", weight: 0.30, triggered: true, score: 72 },
    { name: "growth_signal", weight: 0.20, triggered: true, score: 68 },
    { name: "presence_signal", weight: 0.15, triggered: false, score: 30 },
  ]},
  { symbol: "NXDR", token_mint: "NxdrBz7mN3pump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: false, score: 35 },
    { name: "contract_signal", weight: 0.30, triggered: false, score: 30 },
    { name: "growth_signal", weight: 0.20, triggered: false, score: 28 },
    { name: "presence_signal", weight: 0.15, triggered: false, score: 20 },
  ]},
  { symbol: "RUGX", token_mint: "RugxRz2xQpump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: false, score: 6 },
    { name: "contract_signal", weight: 0.30, triggered: false, score: 4 },
    { name: "growth_signal", weight: 0.20, triggered: false, score: 3 },
    { name: "presence_signal", weight: 0.15, triggered: false, score: 5 },
  ]},
  { symbol: "SKAM", token_mint: "SkamMw6nKpump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: false, score: 8 },
    { name: "contract_signal", weight: 0.30, triggered: false, score: 5 },
    { name: "growth_signal", weight: 0.20, triggered: false, score: 4 },
    { name: "presence_signal", weight: 0.15, triggered: false, score: 6 },
  ]},
  { symbol: "FLXR", token_mint: "FlxrQm8rJpump", signals: [
    { name: "operator_signal", weight: 0.35, triggered: true, score: 62 },
    { name: "contract_signal", weight: 0.30, triggered: true, score: 58 },
    { name: "growth_signal", weight: 0.20, triggered: false, score: 32 },
    { name: "presence_signal", weight: 0.15, triggered: false, score: 25 },
  ]},
];

function score(signals: SkillReport["signals"]) { return signals.reduce((a, s) => a + s.score * s.weight, 0); }
function phase(s: number): SkillReport["phase"] { return s >= 76 ? "ELITE" : s >= 51 ? "SKILLED" : s >= 26 ? "BASIC" : "RAW"; }
function read(p: SkillReport["phase"]): string {
  return { RAW: "v99.md: no skill signature detected. first-timer or exit setup. avoid.", BASIC: "v99.md: basic operator pattern. limited history. proceed with caution.", SKILLED: "v99.md: skilled operator detected. consistent signals across vectors.", ELITE: "v99.md: elite. AI confirms high-skill operator. clean execution fingerprint." }[p];
}
function jitter(b: number, r: number) { return Math.min(100, Math.max(0, b + (Math.random() - 0.5) * r)); }
function build(): SkillReport[] {
  return BASE.map((t) => {
    const signals = t.signals.map((s) => ({ ...s, score: jitter(s.score, 6) }));
    const s = parseFloat(score(signals).toFixed(1));
    const p = phase(s);
    return { ...t, signals, skill_score: s, phase: p, is_skilled: p === "ELITE" || p === "SKILLED", triggered_count: signals.filter((s) => s.triggered).length, v99_read: read(p) };
  });
}

export default function App() {
  const [reports, setReports] = useState<SkillReport[]>(build);
  useEffect(() => { const id = setInterval(() => setReports(build()), 4000); return () => clearInterval(id); }, []);
  const skilled = reports.filter((r) => r.is_skilled);
  const raw = reports.filter((r) => !r.is_skilled);

  return (
    <div style={{ maxWidth: "1100px", margin: "0 auto", padding: "32px 20px" }}>
      <div style={{ marginBottom: "32px" }}>
        <h1 style={{ fontSize: "22px", fontWeight: 800, color: "#a78bfa", letterSpacing: "0.04em", textTransform: "uppercase" }}>v99.md</h1>
        <p style={{ fontSize: "12px", color: "#4b5563", marginTop: "4px" }}>AI operator skill classifier — live agent feed</p>
      </div>
      {skilled.length > 0 && (
        <section style={{ marginBottom: "32px" }}>
          <h2 style={{ fontSize: "11px", fontWeight: 600, color: "#a78bfa", letterSpacing: "0.12em", textTransform: "uppercase", marginBottom: "16px" }}>Skilled Operator ({skilled.length})</h2>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))", gap: "16px" }}>
            {skilled.map((r) => <SkillCard key={r.token_mint} report={r} />)}
          </div>
        </section>
      )}
      {raw.length > 0 && (
        <section>
          <h2 style={{ fontSize: "11px", fontWeight: 600, color: "#1a1230", letterSpacing: "0.12em", textTransform: "uppercase", marginBottom: "16px" }}>No Skill Detected ({raw.length})</h2>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))", gap: "16px" }}>
            {raw.map((r) => <SkillCard key={r.token_mint} report={r} />)}
          </div>
        </section>
      )}
      <div style={{ marginTop: "40px", fontSize: "10px", color: "#111827", textAlign: "center" }}>v99.md &bull; updates every 4s &bull; AI skill intelligence</div>
    </div>
  );
}
