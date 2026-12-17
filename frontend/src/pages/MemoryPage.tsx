import { CustomerInsights } from "../components/memory/CustomerInsights"

export default function MemoryPage() {
  return (
    <section className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">
          Customer Memory
        </h1>

        <CustomerInsights />
      </div>
    </section>
  )
}