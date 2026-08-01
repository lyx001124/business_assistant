<script setup lang="ts">
import { Promotion, VideoPause } from '@element-plus/icons-vue'
import { ref } from 'vue'

const props = defineProps<{ sending: boolean }>()
const emit = defineEmits<{ send: [message: string]; cancel: [] }>()
const text = ref('')

function submit() {
  if (!text.value.trim() || props.sending) return
  emit('send', text.value)
  text.value = ''
}

function keydown(event: KeyboardEvent) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault()
    submit()
  }
}
</script>

<template>
  <div class="composer-wrap">
    <div class="composer">
      <textarea v-model="text" rows="1" maxlength="4000" placeholder="询问订单、库存、客户、API 文档，或生成关系图..." @keydown="keydown"></textarea>
      <button v-if="sending" type="button" class="stop-button" title="停止生成" @click="emit('cancel')"><el-icon><VideoPause /></el-icon></button>
      <button v-else type="button" class="send-button" :disabled="!text.trim()" title="发送" @click="submit"><el-icon><Promotion /></el-icon></button>
    </div>
    <small><span>✦</span> Enter 发送 · Shift + Enter 换行 · 重要业务数据请再次核对</small>
  </div>
</template>
