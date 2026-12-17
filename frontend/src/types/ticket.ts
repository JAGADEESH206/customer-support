export interface Ticket {
  id: number
  customer_id: number
  agent_id?: number
  conversation_id?: number
  issue: string
  description?: string
  priority: string
  status: string
  created_at: string
  updated_at?: string
  resolved_at?: string
}

export interface TicketFormValues {
  customer_id: number
  issue: string
  description?: string
  priority?: "low" | "medium" | "high" | "urgent"
}