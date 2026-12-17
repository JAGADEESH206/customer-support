import { ReactNode } from "react"

export interface StatsCardProps {
  title: string
  value: string | number
  icon?: ReactNode
  trend?: "up" | "down" | "neutral"
  trendValue?: string
  color?: "blue" | "green" | "red" | "yellow"
}

export function StatsCard({
  title,
  value,
  icon: Icon,
  trend,
  trendValue,
  color = "blue",
}: StatsCardProps) {
  const trendClasses = {
    up: "text-green-600",
    down: "text-red-600",
    neutral: "text-gray-500",
  }

  const trendValueDefault = trendValue || (trend === "up" ? "+12%" : "—")

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-5 flex flex-col flex-shrink-0 min-w-[180px]">
      <div className="flex items-start justify-between mb-3">
        <span className="text-sm text-gray-500">{title}</span>
        {trend && (
          <span className={trendClasses[trend]}>
            {trendValueDefault}
          </span>
        )}
      </div>

      <div className="flex-1 flex items-center justify-between">
        <span className="text-3xl font-bold text-gray-900">
          {typeof value === "number" ? value.toLocaleString() : value}
        </span>
      </div>
    </div>
  )
}