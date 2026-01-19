import React, { useState } from "react";
import axios from "axios";

export default function Dashboard() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const sampleData = {
    entries: [
      { day: 1, energy: 4, focus: 4, sleep: 7, avoidance: false },
      { day: 2, energy: 4, focus: 3, sleep: 6.5, avoidance: false },
      { day: 3, energy: 3, focus: 3, sleep: 6, avoidance: false },
      { day: 4, energy: 3, focus: 2, sleep: 5.5, avoidance: true },
      { day: 5, energy: 2, focus: 2, sleep: 5, avoidance: true }
    ]
  };

const analyze = async () => {
  setLoading(true);
  try {
    const response = await axios.post(
      "http://localhost:8000/analyze",
      sampleData,
      {
        headers: {
          "Content-Type": "application/json",
        },
      }
    );
    setResult(response.data);
  } catch (error) {
    console.error("AXIOS ERROR:", error);
    alert("Request failed. Check backend terminal.");
  }
  setLoading(false);
};


  return (
    <div style={{ padding: 30, fontFamily: "Arial, sans-serif" }}>
      <h1>🧠 InnerLoop Dashboard</h1>
      <p>Preventive AI for early life-trajectory instability</p>

      <button
        onClick={analyze}
        style={{ padding: "10px 20px", fontSize: 16 }}
      >
        Analyze Trajectory
      </button>

      {loading && <p>Analyzing...</p>}

      {result && (
        <div style={{ marginTop: 30 }}>
          <h2>Trajectory Stability Index (TSI)</h2>
          <h1>{result.tsi}</h1>

          <h3>Why this happened</h3>
          <ul>
            {result.reasons && result.reasons.map((e, i) => (
              <li key={i}>{e}</li>
            ))}
          </ul>

          <h3>Change Points</h3>
          <p>{result?.change_points?.join(", ") || "None detected"}</p>

          <h3>Counterfactual (Better Sleep)</h3>
          <p>New TSI: {result.counterfactual_sleep_tsi}</p>

          {result.intervention && (
            <div style={{ marginTop: 20, padding: 15, border: "1px solid #ccc" }}>
              <h3>🚨 Intervention Suggested</h3>
              <p><b>{result.intervention.message}</b></p>
              <p>{result.intervention.action}</p>
              <small>Confidence: {result.intervention.confidence}</small>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
