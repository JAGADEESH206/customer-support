export interface Message {
  id: string
  sender: "user" | "agent"
  content: string
  created_at?: string
  memory_tags?: string[]
}

export interface Conversation {
  id: number
  customer_id: number
  title?: string
  started_at?: string
  ended_at?: string
  is_active?: boolean
}

export interface ChatRequest {
  customer_id: number
  message: string
  conversation_id?: number
}

export interface ChatResponse {
  response: string
  conversation_id: number
  message_id: number
  memory_retained: boolean
  suggestions?: string[]
  ticket_created?: boolean
  ticket_id?: number
  escalation_recommended?: boolean
}