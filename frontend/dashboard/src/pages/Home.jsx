import { useContext } from "react";
import { DroneContext } from "../context/DroneContext";
import DroneCard from "../components/DroneCard";
import MapView from "../components/MapView";

export default function Home() {
  const { droneStatus } = useContext(DroneContext);

  return (
    <div className="p-6 space-y-6">
      <DroneCard status={droneStatus} />
      {droneStatus && (
        <MapView
          lat={droneStatus.location.lat}
          lng={droneStatus.location.lng}
        />
      )}
    </div>
  );
}
