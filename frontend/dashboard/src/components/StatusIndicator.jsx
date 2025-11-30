export default function StatusIndicator({ status }) {
  const color = status === "idle" ? "green" :
                status === "moving" ? "blue" :
                "red";

  return (
    <span className={`px-3 py-1 text-white rounded bg-${color}-500`}>
      {status}
    </span>
  );
}
