import { API_BASE, http } from './http'
import type { ChatResponse, DocumentInfo, HealthResponse, Message, SearchResult, Session, StreamEvent } from './types'

export interface AuthResult { access_token: string; token_type: string; user: { id: string; email: string } }

export const businessApi = {
  async login(email: string, password: string): Promise<AuthResult> {
    const result = (await http.post<AuthResult>('/auth/login', { email, password })).data
    localStorage.setItem('business_assistant_token', result.access_token)
    return result
  },
  async health(): Promise<HealthResponse> {
    return (await http.get<HealthResponse>('/health')).data
  },
  async sessions(): Promise<Session[]> {
    return (await http.get<Session[]>('/sessions')).data
  },
  async createSession(title = '新会话'): Promise<Session> {
    return (await http.post<Session>('/sessions', { title })).data
  },
  async deleteSession(sessionId: string): Promise<void> {
    await http.delete(`/sessions/${sessionId}`)
  },
  async messages(sessionId: string): Promise<Message[]> {
    return (await http.get<Message[]>(`/sessions/${sessionId}/messages`)).data
  },
  async chat(sessionId: string, message: string): Promise<ChatResponse> {
    return (await http.post<ChatResponse>(`/sessions/${sessionId}/chat`, { message })).data
  },
  async documents(): Promise<DocumentInfo[]> {
    return (await http.get<DocumentInfo[]>('/documents')).data
  },
  async reindex(): Promise<{ files: number; chunks: number }> {
    return (await http.post<{ files: number; chunks: number }>('/documents/reindex')).data
  },
  async searchDocuments(query: string, limit = 5): Promise<SearchResult[]> {
    const response = await http.post<{ query: string; results: SearchResult[] }>('/documents/search', { query, limit })
    return response.data.results
  },
}

export async function streamChat(
  sessionId: string,
  message: string,
  onEvent: (event: StreamEvent) => void,
  signal?: AbortSignal,
): Promise<void> {
  const token = localStorage.getItem('business_assistant_token')
  const response = await fetch(`${API_BASE}/sessions/${sessionId}/chat/stream`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Accept: 'text/event-stream',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    },
    body: JSON.stringify({ message }),
    signal,
  })
  if (!response.ok) {
    let detail = `请求失败 (${response.status})`
    try {
      const payload = await response.json()
      detail = payload.detail || detail
    } catch {
      // Ignore non-JSON error bodies.
    }
    throw new Error(detail)
  }
  if (!response.body) throw new Error('浏览器未提供流式响应体')

  const reader = response.body.getReader()
  const decoder = new TextDecoder()
  let buffer = ''
  while (true) {
    const { value, done } = await reader.read()
    buffer += decoder.decode(value, { stream: !done })
    const frames = buffer.split(/\r?\n\r?\n/)
    buffer = frames.pop() || ''
    for (const frame of frames) {
      const data = frame
        .split(/\r?\n/)
        .filter((line) => line.startsWith('data:'))
        .map((line) => line.slice(5).trimStart())
        .join('\n')
      if (data) onEvent(JSON.parse(data) as StreamEvent)
    }
    if (done) break
  }
}
