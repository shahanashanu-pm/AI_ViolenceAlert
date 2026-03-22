export default function StatusBar({ fps, conf, alert }) {
  return (
    <div className={`status-bar ${alert ? "status-alert" : ""}`}>
      <span>FPS: <strong>{fps}</strong></span>
      <span>Confidence: <strong>{(conf * 100).toFixed(1)}%</strong></span>
      <span className={`status-badge ${alert ? "badge-red" : "badge-green"}`}>
        {alert ? "⚠ ALERT" : "✔ Normal"}
      </span>
    </div>
  );
}
