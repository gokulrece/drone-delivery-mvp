import { useEffect, useState } from "react";
import { useApi } from "../hooks/useApi";
import TransactionTimeline from "../components/TransactionTimeline";

export default function DeliveryHistory() {
  const { get } = useApi();
  const [txs, setTxs] = useState([]);

  useEffect(() => {
    const load = async () => {
      const data = await get("/hydra/transactions");
      setTxs(data);
    };
    load();
  }, []);

  return (
    <div className="p-6">
      <TransactionTimeline txs={txs} />
    </div>
  );
}
