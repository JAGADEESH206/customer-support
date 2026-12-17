import { KnowledgeBaseList } from "../components/knowledge-base/KnowledgeBaseList"
import { KnowledgeBaseCreate } from "../components/knowledge-base/KnowledgeBaseCreate"

export default function KnowledgeBasePage() {
  return (
    <section className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">
          Knowledge Base
        </h1>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
          <KnowledgeBaseList />
          <KnowledgeBaseCreate />
        </div>
      </div>
    </section>
  )
}