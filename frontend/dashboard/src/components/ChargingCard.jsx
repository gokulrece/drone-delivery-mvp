export default function ChargingCard({ station }) {
  return (
    <div className="p-4 bg-white shadow rounded-lg">
      <h2 className="text-lg font-bold">Charging Station</h2>
      <p>Available Slots: {station.available}</p>
      <p>Charging: {station.charging}</p>
    </div>
  );
}
