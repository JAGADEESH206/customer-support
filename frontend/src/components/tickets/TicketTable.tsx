import { ReactNode } from "react"
import { TicketCard } from "./TicketCard"

export interface TicketTableProps {
  tickets: {
    id: number
    issue: string
    priority: string
    status: string
    customer_name: string
    created_at: string
  }[]
  onResolve?: (ticketId: number) => void
}

export function TicketTable({ tickets, onResolve }: TicketTableProps) {
  return (
    <div className="overflow-x-auto">
      <table className="w-full rounded-lg border border-gray-200">
        <thead>
          <tr className="bg-gray-50">
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Issue
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Priority
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Status
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Customer
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Created
            </th>
            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Actions
            </th>
          </tr>
        </thead>
        <tbody>
          {tickets.map((ticket) => (
            <tr key={ticket.id} className="border-b border-gray-100 hover:bg-gray-50">
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-sm font-medium text-gray-900">
                  {ticket.issue}
                </div>
              </td>
              <td className="px-6 py-4">
                <span className={`px-2 py-1 rounded text-xs font-medium ${{
                  low: "bg-green-100 text-green-800",
                  medium: "bg-yellow-100 text-yellow-800",
                  high: "bg-red-100 text-red-800",
                  urgent: "bg-red-900 text-white",
                }[ticket.priority] || "bg-yellow-100 text-yellow-800"}`}>
                  {ticket.priority}
                </span>
              </td>
              <td className="px-6 py-4">
                <span className={`px-2 py-1 rounded text-xs font-medium ${{
                  open: "bg-gray-100 text-gray-700",
                  in_progress: "bg-blue-100 text-blue-700",
                  resolved: "bg-green-100 text-gray-800",
                  escalated: "bg-red-100 text-red-700",
                  closed: "bg-gray-100 text-gray-500",
                }[ticket.status] || "bg-gray-100 text-gray-700"}`}>
                  {ticket.status}
                </span>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-sm text-gray-700">
                  {ticket.customer_name}
                </div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-xs text-gray-500">
                  {new Date(ticket.created_at).toLocaleDateString()}
                </div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                {ticket.status !== "closed" && (
                  <button
                    onClick={() => onResolve?.(ticket.id)}
                    className="text-xs font-medium text-blue-600 hover:text-blue-800"
                  >
                    Resolve
                  </button>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}