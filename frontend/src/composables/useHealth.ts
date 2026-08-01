import { onBeforeUnmount, onMounted, ref } from 'vue'
import { businessApi } from '@/api/business'
import type { HealthResponse } from '@/api/types'

export function useHealth() {
  const health = ref<HealthResponse | null>(null)
  const checking = ref(false)
  let timer: ReturnType<typeof setInterval> | undefined

  async function refresh(): Promise<void> {
    checking.value = true
    try {
      health.value = await businessApi.health()
    } catch {
      health.value = null
    } finally {
      checking.value = false
    }
  }

  onMounted(() => {
    void refresh()
    timer = setInterval(refresh, 30_000)
  })
  onBeforeUnmount(() => timer && clearInterval(timer))

  return { health, checking, refresh }
}

