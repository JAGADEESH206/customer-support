import { CustomerTable } from "../components/tickets/CustomerTable"
import { CustomerFilters } from "../components/common/CustomerFilters"
import { CustomerCreate } from "../components/customers/CustomerCreate"

export default function CustomersPage() {
  return (
    <section className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">
          Customers
        </h1>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          <CustomerFilters />
          <CustomerCreate />
        </div>

        <CustomerTable />
      </div>
    </section>
  )
}