import { StatsCards } from "../components/dashboard/StatsCard"
import { AnalyticsChart } from "../components/dashboard/AnalyticsChart"
import { RecentActivity } from "../components/dashboard/RecentActivity"

export default function DashboardPage() {
  return (
    <section className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">
          Dashboard
        </h1>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <StatsCards />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <AnalyticsChart />
          <RecentActivity />
        </div>
      </div>
    </section>
  )
}