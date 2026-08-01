import { createPinia, setActivePinia } from 'pinia'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { nextTick, watch } from 'vue'

import { streamChat } from '@/api/business'
import { useChatStore } from './chat'

vi.mock('@/api/business', () => ({
  businessApi: {
    sessions: vi.fn().mockResolvedValue([]),
    createSession: vi.fn(),
  },
  streamChat: vi.fn(),
}))

describe('chat store streaming', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
    vi.clearAllMocks()
  })

  it('updates the reactive assistant message for every SSE delta', async () => {
    const store = useChatStore()
    store.activeSessionId = 'session-1'
    const snapshots: string[] = []
    const stop = watch(
      () => store.messages.map((message) => message.content).join('|'),
      (value) => snapshots.push(value),
      { flush: 'sync' },
    )
    vi.mocked(streamChat).mockImplementation(async (_session, _message, onEvent) => {
      onEvent({ type: 'reply_delta', delta: '实时' })
      await nextTick()
      onEvent({ type: 'reply_delta', delta: '回复' })
      onEvent({ type: 'complete' })
    })

    await store.send('查询订单')

    expect(store.messages.at(-1)?.content).toBe('实时回复')
    expect(snapshots).toContain('查询订单|实时')
    expect(snapshots).toContain('查询订单|实时回复')
    stop()
  })
})
