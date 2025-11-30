import { Link } from "react-router-dom";

export default function Sidebar() {
  return (
    <div className="w-60 h-screen bg-gray-800 text-white p-5 space-y-4">
      <Link to="/" className="block hover:text-blue-400">Home</Link>
      <Link to="/drone" className="block hover:text-blue-400">Drone Status</Link>
      <Link to="/history" className="block hover:text-blue-400">Delivery History</Link>
      <Link to="/wallet" className="block hover:text-blue-400">Wallet Connect</Link>
    </div>
  );
}
