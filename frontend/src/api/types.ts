export interface Session {
  id: string
  title: string
  created_at: string
  updated_at: string
}

export interface TraceStep {
  type: string
  title: string
  detail?: string
  agent?: string
}

export interface Trace {
  route?: string
  agents_used?: string[]
  steps?: TraceStep[]
}

export interface Message {
  id: string
  session_id: string
  role: 'user' | 'assistant'
  content: string
  request_id?: string | null
  trace?: Trace | null
  created_at: string
  streaming?: boolean
  error?: boolean
}

export interface ChatResponse {
  reply: string
  success: boolean
  error?: string | null
  error_type?: string | null
  request_id: string
  trace: Trace
  session_id: string
  sql?: string | null
  tool_result?: Record<string, unknown> | null
}

export interface HealthResponse {
  status: 'healthy' | 'degraded'
  services: Record<string, boolean>
}

export interface DocumentInfo {
  source: string
  doc_type?: string
  method?: string
  path?: string
  permission?: string
}

export interface SearchResult {
  content: string
  metadata: DocumentInfo
  score: number
}

export interface StreamEvent {
  type: 'status' | 'route' | 'tool_start' | 'tool_result' | 'reply_delta' | 'trace' | 'complete' | 'error'
  status?: string
  route?: string
  tool?: string
  result?: Record<string, unknown>
  delta?: string
  trace?: Trace
  success?: boolean
  error?: string
  request_id?: string
}

