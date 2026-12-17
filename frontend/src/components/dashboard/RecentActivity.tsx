import { ReactNode } from "react"

export interface RecentActivityProps {
  activities: Array<{
    id: number
    title: string
    description: string
    time: string
    type: "ticket" | "message" | "memory"
  }>
}

export function RecentActivity({ activities }: RecentActivityProps) {
  const activityTypes = {
    ticket: "Ticket",
    message: "Message",
    memory: "Memory",
  }

  const typeClasses = {
    ticket: "bg-blue-100 text-blue-700",
    message: "bg-purple-100 text-purple-700",
    memory: "bg-green-100 text-green-700",
  }

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4">
      <h3 className="text-sm font-medium text-gray-500 mb-3 uppercase tracking-wider">
        Recent Activity
      </h3>
      <div className="space-y-3 max-h-[200px] overflow-y-auto">
        {activities.map((activity) => (
          <div
            key={activity.id}
            className={`flex items-start gap-3 p-3 rounded-lg ${
              typeClasses[activity.type] || typeClasses.ticket
            }`}
          >
            <div className="w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0">
              {activityTypes[activity.type].charAt(0)}
            </div>
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-gray-900 line-clamp-1">
                {activity.title}
              </p>
              <p className="text-xs text-gray-500 line-clamp-1">
                {activity.description}
              </p>
            </div>
            <span className="text-xs text-gray-400 ml-auto">
              {new Date(activity.time).toLocaleTimeString()}
            </span>
          </div>
        ))}
      </div>
    </div>
  )
}