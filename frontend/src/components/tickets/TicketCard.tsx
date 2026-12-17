import { ReactNode } from "react"

export interface TicketCardProps {
  ticket: {
    id: number
    issue: string
    priority: string
    status: string
    customer_name: string
    created_at: string
  }
  onResolve?: (ticketId: number) => void
}

export function TicketCard({ ticket, onResolve }: TicketCardProps) {
  const priorityClasses = {
    low: "bg-green-100 text-green-800",
    medium: "bg-yellow-100 text-yellow-800",
    high: "bg-red-100 text-red-800",
    urgent: "bg-red-900 text-white",
  }

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4 hover:shadow-md transition-shadow cursor-pointer">
      <div className="flex justify-between items-start">
        <div>
          <h3 className="font-medium text-gray-900 truncate">
            {ticket.issue}
          </h3>
          <p className="text-sm text-gray-500 line-clamp-2">
            {ticket.description || "No description provided"}
          </p>
        </div>

        <span className={`px-2 py-1 rounded text-xs font-medium ${priorityClasses[ticket.priority] || priorityClasses.medium}`}>
          {ticket.priority}
        </span>
      </div>

      <div className="mt-3 pt-3 border-t border-gray-100">
        <p className="text-xs text-gray-500">
          Created: {new Date(ticket.created_at).toLocaleDateString()}
        </p>
        {ticket.status !== "closed" && (
          <button
            onClick={() => onResolve?.(ticket.id)}
            className="mt-2 text-xs font-medium text-blue-600 hover:text-blue-800"
          >
            Resolve
          </button>
        )}
      </div>
    </div>
  )
}