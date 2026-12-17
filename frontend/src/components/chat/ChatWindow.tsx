import { useState } from "react"
import { useAuth } from "../../context/AuthContext"
import axios from "../../services/api"

type Message = {
  id: string
  sender: "user" | "agent"
  content: string
  created_at?: string
}

export default function ChatWindow() {
  const { user, token } = useAuth()
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState("")
  const [isLoading, setIsLoading] = useState(false)

  // Load conversation messages on mount
  useEffect(() => {
    const loadMessages = async () => {
      try {
        if (!token) return

        const response = await fetch(
          "http://localhost:8000/api/v1/chat/conversations/1",
          {
            headers: {
              "Authorization": `Bearer ${token}`,
            },
          }
        )
        if (response.ok) {
          const data = await response.json()
          setMessages(data.messages || [])
        }
      } catch (error) {
        console.error("Failed to load messages:", error)
      }
    }

    loadMessages()
  }, [token])

  const sendMessage = async () => {
    if (!input.trim() || !token) return

    const messageContent = input.trim()
    setInput("")

    // Add user message immediately
    setMessages(prev => [...prev, {
      id: Date.now().toString(),
      sender: "user",
      content: messageContent,
    }])

    setIsLoading(true)

    try {
      const response = await fetch(
        "http://localhost:8000/api/v1/chat",
        {
          method: "POST",
          headers: {
            "Authorization": `Bearer ${token}`,
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            customer_id: 1,
            message: messageContent,
            conversation_id: 1,
          }),
          credentials: "include",
        }
      )

      if (response.ok) {
        const data = await response.json()
        // Add agent response
        setMessages(prev => [...prev, {
          id: Date.now().toString(),
          sender: "agent",
          content: data.response || "I'm not sure how to help with that.",
        }])
      } else {
        const error = await response.json()
        setMessages(prev => [...prev, {
          id: Date.now().toString(),
          sender: "system",
          content: `Error: ${error.detail || "Something went wrong"}`,
        }])
      }
    } catch (error) {
      setMessages(prev => [...prev, {
        id: Date.now().toString(),
        sender: "system",
        content: "Connection error. Please try again.",
      }])
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="h-[600px] overflow-y-auto space-y-4 p-4">
      {/* Messages area */}
      <div className="space-y-3 max-h-[500px] overflow-y-auto">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`max-w-xs p-3 rounded-lg ${
              msg.sender === "user"
                ? "ml-auto bg-blue-50 text-blue-900 last:mr-0"
                : "mr-auto bg-gray-100 text-gray-900 last:ml-0"
            }`}
          >
            <p className="whitespace-pre-wrap">{msg.content}</p>
            <p className="text-xs text-gray-500 mt-1">
              {new Date(msg.created_at || Date.now()).toLocaleTimeString()}
            </p>
          </div>
        ))}

        {/* Loading state when agent is thinking */}
        {isLoading && messages.length > 0 && (
          <div key="loading" className="max-w-xs p-3 rounded-lg mr-auto bg-gray-100 text-gray-900">
            <p className="whitespace-pre-wrap">Agent is thinking...</p>
            <p className="text-xs text-gray-500 mt-1">...</p>
          </div>
        )}

        {/* Auto-scroll to bottom when new messages arrive */}
        <script
          dangerouslySetInnerHTML={{
            __html: `
              const container = document.querySelector('div[class*=\"max-h-[500px]\"]');
              if (container) {
                container.scrollTo({
                  top: container.scrollHeight,
                  behavior: 'smooth'
                });
              }
            `,
          }}
        />
      </div>

      {/* Input area */}
      <div className="flex gap-3 pt-4">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === "Enter" && sendMessage()}
          placeholder="Type a message..."
          className="flex-1 border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
          disabled={isLoading}
        />
        <button
          onClick={sendMessage}
          disabled={isLoading || !input.trim()}
          className={`px-5 py-2 rounded-lg ${
            isLoading || !input.trim()
              ? "opacity-50 cursor-not-allowed"
              : "bg-blue-600 text-white hover:bg-blue-700 transition-colors"
          }`}
        >
          {isLoading ? "Sending..." : "Send"}
        </button>
      </div>
    </div>
  )
}