import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";
import Home from "./pages/Home";
import DroneStatus from "./pages/DroneStatus";
import DeliveryHistory from "./pages/DeliveryHistory";
import WalletConnect from "./pages/WalletConnect";
import { DroneProvider } from "./context/DroneContext";

export default function App() {
  return (
    <DroneProvider>
      <BrowserRouter>
        <div className="flex">
          <Sidebar />
          <div className="flex-1">
            <Navbar />
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/drone" element={<DroneStatus />} />
              <Route path="/history" element={<DeliveryHistory />} />
              <Route path="/wallet" element={<WalletConnect />} />
            </Routes>
          </div>
        </div>
      </BrowserRouter>
    </DroneProvider>
  );
}
