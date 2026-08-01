import { fireEvent, render } from '@testing-library/vue'
import { describe, expect, it } from 'vitest'
import ChatComposer from './ChatComposer.vue'

describe('ChatComposer', () => {
  it('sends on Enter and clears the input', async () => {
    const view = render(ChatComposer, { props: { sending: false } })
    const input = view.getByPlaceholderText('询问订单、库存、客户、API 文档，或生成关系图...')
    await fireEvent.update(input, '查询库存')
    await fireEvent.keyDown(input, { key: 'Enter' })
    expect(view.emitted().send?.[0]).toEqual(['查询库存'])
    expect((input as HTMLTextAreaElement).value).toBe('')
  })

  it('keeps the draft with Shift+Enter', async () => {
    const view = render(ChatComposer, { props: { sending: false } })
    const input = view.getByRole('textbox')
    await fireEvent.update(input, '第一行')
    await fireEvent.keyDown(input, { key: 'Enter', shiftKey: true })
    expect(view.emitted().send).toBeUndefined()
  })
})

