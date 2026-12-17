export interface TicketStatusProps {
  status: string
  onChange?: (newStatus: string) => void
}

export function TicketStatus({ status, onChange }: TicketStatusProps) {
  const statusOptions = [
    { value: "open", label: "Open" },
    { value: "in_progress", label: "In Progress" },
    { value: "resolved", label: "Resolved" },
    { value: "escalated", label: "Escalated" },
    { value: "closed", label: "Closed" },
  ]

  const statusClasses = {
    open: "bg-gray-100 text-gray-700",
    in_progress: "bg-blue-100 text-blue-700",
    resolved: "bg-green-100 text-gray-800",
    escalated: "bg-red-100 text-red-700",
    closed: "bg-gray-100 text-gray-500",
  }

  return (
    <div className="flex items-center gap-2">
      <span className={`px-2 py-1 rounded text-xs font-medium ${statusClasses[status] || statusClasses.open}`}>
        {status}
      </span>

      {onChange && (
        <select
          value={status}
          onChange={(e) => onChange(e.target.value)}
          className="ml-2 rounded border py-1 px-2 text-sm"
        >
          {statusOptions.map((opt) => (
            <option key={opt.value} value={opt.value}>
              {opt.label}
            </option>
          ))}
        </select>
      )}
    </div>
  )
}