<script setup lang="ts">
import { Delete, EditPen, Plus, Search } from '@element-plus/icons-vue'
import { computed, ref } from 'vue'
import { useChatStore } from '@/stores/chat'

defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const store = useChatStore()
const keyword = ref('')
const filtered = computed(() => store.sessions.filter((item) => item.title.toLowerCase().includes(keyword.value.toLowerCase())))

async function newSession() {
  await store.createSession()
  emit('close')
}

async function choose(id: string) {
  await store.selectSession(id)
  emit('close')
}

async function remove(id: string) {
  await store.removeSession(id)
}
</script>

<template>
  <aside :class="['session-sidebar', { open }]">
    <div class="sidebar-companion"><span>✦</span><div><strong>明日香的作战台</strong><small>让每个数据问题都有答案</small></div></div>
    <button class="new-session" type="button" @click="newSession"><el-icon><Plus /></el-icon>开启新对话</button>
    <label class="session-search">
      <el-icon><Search /></el-icon>
      <input v-model="keyword" placeholder="搜索历史会话" />
    </label>
    <div class="sidebar-label">最近会话</div>
    <div v-if="store.loadingSessions" class="sidebar-empty">正在加载...</div>
    <div v-else-if="!filtered.length" class="sidebar-empty">还没有历史会话</div>
    <div class="session-list">
      <button
        v-for="session in filtered"
        :key="session.id"
        :class="['session-item', { active: session.id === store.activeSessionId }]"
        type="button"
        @click="choose(session.id)"
      >
        <span class="session-icon"><el-icon><EditPen /></el-icon></span>
        <span class="session-copy"><strong>{{ session.title }}</strong><small>{{ new Date(session.updated_at).toLocaleString('zh-CN') }}</small></span>
        <span class="delete-session" role="button" tabindex="0" @click.stop="remove(session.id)"><el-icon><Delete /></el-icon></span>
      </button>
    </div>
    <div class="sidebar-footer">
      <span>MySQL</span><span>Chroma</span><span>Redis</span><i>READY</i>
    </div>
  </aside>
  <button v-if="open" class="sidebar-backdrop" aria-label="关闭侧栏" @click="emit('close')"></button>
</template>
