import { useContext } from "react";
import { DroneContext } from "../context/DroneContext";
import StatusIndicator from "../components/StatusIndicator";

export default function DroneStatus() {
  const { droneStatus } = useContext(DroneContext);

  if (!droneStatus) return <div>Loading...</div>;

  return (
    <div className="p-6 space-y-3">
      <h2 className="text-2xl font-bold flex items-center gap-3">
        Drone Status <StatusIndicator status={droneStatus.state} />
      </h2>

      <p><b>Battery:</b> {droneStatus.battery}%</p>
      <p><b>Task:</b> {droneStatus.task}</p>
      <p><b>Coords:</b> {droneStatus.location.lat}, {droneStatus.location.lng}</p>
    </div>
  );
}
