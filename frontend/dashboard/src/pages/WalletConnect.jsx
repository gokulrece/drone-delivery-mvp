import { useApi } from "../hooks/useApi";
import { useState } from "react";

export default function WalletConnect() {
  const { post } = useApi();
  const [result, setResult] = useState(null);

  const simulatePayment = async () => {
    const res = await post("/cardano/build", {
      from: "dispatcher",
      to: "drone",
      amount: 5000000
    });
    setResult(res);
  };

  return (
    <div className="p-6 space-y-4">
      <button
        onClick={simulatePayment}
        className="px-4 py-2 bg-blue-600 text-white rounded"
      >
        Simulate Cardano Payment
      </button>
      {result && <pre className="bg-gray-100 p-4 rounded">{JSON.stringify(result, null, 2)}</pre>}
    </div>
  );
}
