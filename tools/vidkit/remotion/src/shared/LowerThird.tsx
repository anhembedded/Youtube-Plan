import React from "react";

export interface LowerThirdProps {
  title: string;
  subtitle?: string;
  accent?: string;
}

export const LowerThird: React.FC<LowerThirdProps> = ({ title, subtitle, accent = "#E5B85C" }) => (
  <div style={{ position: "absolute", left: 72, bottom: 96, padding: "14px 22px", borderLeft: `4px solid ${accent}`, background: "rgba(18,22,26,0.86)", color: "#F5F2EB" }}>
    <div style={{ fontSize: 32, fontWeight: 700 }}>{title}</div>
    {subtitle ? <div style={{ fontSize: 20, opacity: 0.85, marginTop: 4 }}>{subtitle}</div> : null}
  </div>
);
