export interface MemoryEntry {
  key: string
  value: any
  metadata?: any
  created_at?: string
}

export interface CustomerHistory {
  context: string
  similar_problems: any[]
  preferences: any[]
  total_memories: boolean
}

export interface CustomerInsights {
  summary: string
  patterns: {
    patterns: { type: string; count: number }[]
    success_rate: number
    total_problems: number
  }
  journey: {
    total_events: number
    recent_events: any[]
    journey_length: number
  }
  recurring_issues: Array<{ issue: string; count: number }>
  total_memories: number
}