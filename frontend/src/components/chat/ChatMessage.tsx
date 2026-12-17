import { ReactNode } from "react"

export interface ChatMessageProps {
  sender: "user" | "agent"
  content: string
  timestamp?: string
  className?: string
}

export function ChatMessage({ sender, content, timestamp, className }: ChatMessageProps) {
  const isUser = sender === "user"

  return (
    <div className={`mb-3 rounded-lg ${
      isUser ? "ml-auto" : "mr-auto"
    } ${className || ""}`}>
      <p className="whitespace-pre-wrap break-words">
        {content}
      </p>
      {timestamp && (
        <p className="text-xs text-gray-500 mt-1">
          {new Date(timestamp).toLocaleTimeString()}
        </p>
      )}
    </div>
  )
}