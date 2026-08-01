import { render } from '@testing-library/vue'
import { describe, expect, it } from 'vitest'
import MessageBubble from './MessageBubble.vue'

describe('MessageBubble', () => {
  it('renders markdown tables and sanitizes unsafe HTML', () => {
    const view = render(MessageBubble, {
      props: {
        message: {
          id: '1', session_id: 's1', role: 'assistant', created_at: '2026-08-01T08:00:00Z',
          content: '| 商品 | 库存 |\n|---|---|\n| Desk | 18 |\n<script>alert(1)</script>',
        },
      },
    })
    expect(view.container.querySelector('table')).not.toBeNull()
    expect(view.container.querySelector('script')).toBeNull()
    expect(view.getByText('Desk')).toBeTruthy()
  })
})
