export default function TransactionTimeline({ txs }) {
  return (
    <div className="bg-white shadow p-4 rounded-lg">
      <h2 className="font-bold text-lg mb-3">Micro-Transactions</h2>

      <ul className="border-l-2 border-gray-300 pl-4">
        {txs.map((tx, i) => (
          <li key={i} className="mb-3">
            <div className="text-sm font-semibold">{tx.type}</div>
            <div className="text-xs text-gray-500">{tx.timestamp}</div>
          </li>
        ))}
      </ul>
    </div>
  );
}
