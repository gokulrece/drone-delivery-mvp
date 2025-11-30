export default function DroneCard({ status }) {
  if (!status) return <div>Loading...</div>;

  return (
    <div className="p-4 bg-white shadow rounded-lg w-full">
      <h2 className="text-xl font-bold">Drone Status</h2>
      <p>Drone ID: {status.id}</p>
      <p>Battery: {status.battery}%</p>
      <p>Current Task: {status.task}</p>
      <p>Location: {status.location.lat}, {status.location.lng}</p>
    </div>
  );
}
