import { afterEach, vi } from 'vitest'
import { cleanup } from '@testing-library/vue'
import { config } from '@vue/test-utils'

afterEach(() => {
  cleanup()
  vi.restoreAllMocks()
})

Object.defineProperty(globalThis, 'crypto', {
  value: { randomUUID: () => '00000000-0000-4000-8000-000000000001' },
  configurable: true,
})

class ResizeObserverMock {
  observe() {}
  unobserve() {}
  disconnect() {}
}

globalThis.ResizeObserver = ResizeObserverMock

config.global.stubs = { 'el-icon': { template: '<span><slot /></span>' } }
