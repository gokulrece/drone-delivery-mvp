import { createContext, useState, useEffect } from "react";
import { useApi } from "../hooks/useApi";

export const DroneContext = createContext();

export const DroneProvider = ({ children }) => {
  const { get } = useApi();
  const [droneStatus, setDroneStatus] = useState(null);

  useEffect(() => {
    const fetchStatus = async () => {
      const data = await get("/drone/status");
      setDroneStatus(data);
    };
    fetchStatus();
    const interval = setInterval(fetchStatus, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <DroneContext.Provider value={{ droneStatus }}>
      {children}
    </DroneContext.Provider>
  );
};
