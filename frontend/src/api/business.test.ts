import { describe, expect, it, vi } from 'vitest'
import { streamChat } from './business'
import type { StreamEvent } from './types'

describe('streamChat', () => {
  it('parses SSE frames split across network chunks', async () => {
    const encoder = new TextEncoder()
    const body = new ReadableStream({
      start(controller) {
        controller.enqueue(encoder.encode('data: {"type":"route","route":"data'))
        controller.enqueue(encoder.encode('base"}\n\ndata: {"type":"reply_delta","delta":"你好"}\n\n'))
        controller.close()
      },
    })
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(body, { status: 200 })))
    const events: StreamEvent[] = []
    await streamChat('session-1', '查询库存', (event) => events.push(event))
    expect(events).toEqual([
      { type: 'route', route: 'database' },
      { type: 'reply_delta', delta: '你好' },
    ])
  })

  it('surfaces backend errors', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ detail: '会话不存在' }), {
        status: 404,
        headers: { 'Content-Type': 'application/json' },
      }),
    ))
    await expect(streamChat('missing', 'hello', () => undefined)).rejects.toThrow('会话不存在')
  })

  it('adds bearer token to the SSE request', async () => {
    localStorage.setItem('business_assistant_token', 'token-123')
    const fetchMock = vi.fn().mockResolvedValue(new Response('', { status: 200 }))
    vi.stubGlobal('fetch', fetchMock)
    await streamChat('session-1', 'hello', () => undefined)
    expect(fetchMock.mock.calls[0][1].headers.Authorization).toBe('Bearer token-123')
  })
})
