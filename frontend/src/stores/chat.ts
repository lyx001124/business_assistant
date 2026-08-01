import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import { businessApi, streamChat } from '@/api/business'
import { errorMessage } from '@/api/http'
import type { Message, Session, StreamEvent } from '@/api/types'

const now = () => new Date().toISOString()
let localIdSequence = 0
const localId = () => `local_${crypto.randomUUID()}_${localIdSequence++}`

export const useChatStore = defineStore('chat', () => {
  const sessions = ref<Session[]>([])
  const activeSessionId = ref<string | null>(null)
  const messages = ref<Message[]>([])
  const loadingSessions = ref(false)
  const loadingMessages = ref(false)
  const sending = ref(false)
  const streamStatus = ref('')
  const currentRoute = ref('')
  const currentTool = ref('')
  const lastError = ref('')
  let streamController: AbortController | null = null

  const activeSession = computed(() => sessions.value.find((item) => item.id === activeSessionId.value) || null)

  async function loadSessions(): Promise<void> {
    loadingSessions.value = true
    lastError.value = ''
    try {
      sessions.value = await businessApi.sessions()
      if (!activeSessionId.value && sessions.value.length) {
        await selectSession(sessions.value[0].id)
      }
    } catch (error) {
      lastError.value = errorMessage(error)
    } finally {
      loadingSessions.value = false
    }
  }

  async function createSession(title = '新会话'): Promise<Session | null> {
    try {
      const created = await businessApi.createSession(title)
      sessions.value.unshift(created)
      activeSessionId.value = created.id
      messages.value = []
      return created
    } catch (error) {
      lastError.value = errorMessage(error)
      return null
    }
  }

  async function selectSession(sessionId: string): Promise<void> {
    if (sending.value) cancelStream()
    activeSessionId.value = sessionId
    loadingMessages.value = true
    lastError.value = ''
    try {
      messages.value = await businessApi.messages(sessionId)
    } catch (error) {
      lastError.value = errorMessage(error)
      messages.value = []
    } finally {
      loadingMessages.value = false
    }
  }

  async function removeSession(sessionId: string): Promise<void> {
    try {
      await businessApi.deleteSession(sessionId)
      sessions.value = sessions.value.filter((item) => item.id !== sessionId)
      if (activeSessionId.value === sessionId) {
        activeSessionId.value = null
        messages.value = []
        if (sessions.value.length) await selectSession(sessions.value[0].id)
      }
    } catch (error) {
      lastError.value = errorMessage(error)
    }
  }

  function updateAssistant(assistantId: string, changes: Partial<Message>): Message | null {
    const index = messages.value.findIndex((item) => item.id === assistantId)
    const current = messages.value[index]
    if (!current || current.role !== 'assistant') return null
    const updated = { ...current, ...changes }
    messages.value.splice(index, 1, updated)
    return updated
  }

  function applyStreamEvent(event: StreamEvent, assistantId: string): void {
    if (event.type === 'status') streamStatus.value = '正在分析请求'
    if (event.type === 'route') {
      currentRoute.value = event.route || ''
      streamStatus.value = '已选择处理路径'
    }
    if (event.type === 'tool_start') {
      currentTool.value = event.tool || ''
      streamStatus.value = '正在调用业务工具'
    }
    const assistant = messages.value.find((item) => item.id === assistantId)
    if (!assistant || assistant.role !== 'assistant') return
    if (event.type === 'reply_delta') {
      updateAssistant(assistantId, { content: assistant.content + (event.delta || '') })
    }
    if (event.type === 'trace') updateAssistant(assistantId, { trace: event.trace || {} })
    if (event.type === 'error') {
      updateAssistant(assistantId, {
        error: true,
        content: assistant.content + (event.error || '处理失败'),
      })
    }
    if (event.type === 'complete') streamStatus.value = '处理完成'
  }

  async function send(message: string): Promise<void> {
    const text = message.trim()
    if (!text || sending.value) return
    let sessionId = activeSessionId.value
    if (!sessionId) sessionId = (await createSession(text.slice(0, 30)))?.id || null
    if (!sessionId) return

    const userMessage: Message = {
      id: localId(), session_id: sessionId, role: 'user', content: text, created_at: now(),
    }
    const assistantMessage: Message = {
      id: localId(), session_id: sessionId, role: 'assistant', content: '', created_at: now(), streaming: true,
    }
    messages.value.push(userMessage, assistantMessage)
    const assistantId = assistantMessage.id
    sending.value = true
    lastError.value = ''
    streamStatus.value = '正在连接助手'
    currentRoute.value = ''
    currentTool.value = ''
    streamController = new AbortController()
    try {
      await streamChat(sessionId, text, (event) => applyStreamEvent(event, assistantId), streamController.signal)
      const assistant = messages.value.find((item) => item.id === assistantId)
      if (assistant && !assistant.content) {
        updateAssistant(assistantId, { content: '请求已完成，但没有返回正文。' })
      }
    } catch (error) {
      const assistant = messages.value.find((item) => item.id === assistantId)
      if (!assistant) return
      if (error instanceof DOMException && error.name === 'AbortError') {
        updateAssistant(assistantId, { content: assistant.content || '已停止生成。' })
      } else {
        const content = assistant.content || errorMessage(error)
        updateAssistant(assistantId, { error: true, content })
        lastError.value = content
      }
    } finally {
      updateAssistant(assistantId, { streaming: false })
      sending.value = false
      streamController = null
      await refreshSessionList()
    }
  }

  function cancelStream(): void {
    streamController?.abort()
  }

  async function retryLast(): Promise<void> {
    const lastUser = [...messages.value].reverse().find((item) => item.role === 'user')
    if (lastUser) await send(lastUser.content)
  }

  async function refreshSessionList(): Promise<void> {
    try {
      sessions.value = await businessApi.sessions()
    } catch {
      // Chat already succeeded; a sidebar refresh failure is non-fatal.
    }
  }

  return {
    sessions, activeSessionId, activeSession, messages, loadingSessions, loadingMessages,
    sending, streamStatus, currentRoute, currentTool, lastError,
    loadSessions, createSession, selectSession, removeSession, send, cancelStream, retryLast,
  }
})
