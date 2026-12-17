import { ChatWindow } from "../components/chat/ChatWindow"
import { MemoryIndicator } from "../components/common/MemoryIndicator"

export default function ChatPage() {
  return (
    <section className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">
          AI Support Chat
        </h1>

        <MemoryIndicator />

        <ChatWindow />
      </div>
    </section>
  )
}