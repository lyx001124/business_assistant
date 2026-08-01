<script setup lang="ts">
import { computed } from 'vue'
import { marked } from 'marked'
import DOMPurify from 'dompurify'
import { StarFilled, User } from '@element-plus/icons-vue'
import type { Message } from '@/api/types'
import TracePanel from './TracePanel.vue'

const props = defineProps<{ message: Message }>()
marked.setOptions({ breaks: true, gfm: true })
const rendered = computed(() => DOMPurify.sanitize(marked.parse(props.message.content || '') as string))
</script>

<template>
  <article :class="['message-row', message.role, { error: message.error }]">
    <div class="message-avatar"><el-icon><User v-if="message.role === 'user'" /><StarFilled v-else /></el-icon></div>
    <div class="message-body">
      <div class="message-meta"><strong>{{ message.role === 'user' ? '你' : '明日香 · Stone 助手' }}</strong><span>{{ new Date(message.created_at).toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }) }}</span></div>
      <div class="markdown-body" v-html="rendered"></div>
      <span v-if="message.streaming" class="typing-cursor"></span>
      <TracePanel v-if="message.trace && Object.keys(message.trace).length" :trace="message.trace" />
    </div>
  </article>
</template>
