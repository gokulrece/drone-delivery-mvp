import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import "leaflet/dist/leaflet.css";

export default function MapView({ lat, lng }) {
  return (
    <div className="w-full h-80 shadow rounded-lg overflow-hidden">
      <MapContainer center={[lat, lng]} zoom={15} className="w-full h-full">
        <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
        <Marker position={[lat, lng]}>
          <Popup>Drone Location</Popup>
        </Marker>
      </MapContainer>
    </div>
  );
}
