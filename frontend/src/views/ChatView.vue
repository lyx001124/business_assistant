<script setup lang="ts">
import { nextTick, onMounted, ref, watch } from 'vue'
import { Menu, RefreshRight, TrendCharts } from '@element-plus/icons-vue'
import ChatComposer from '@/components/ChatComposer.vue'
import MessageBubble from '@/components/MessageBubble.vue'
import SessionSidebar from '@/components/SessionSidebar.vue'
import AnimeGuide from '@/components/AnimeGuide.vue'
import { useChatStore } from '@/stores/chat'

const store = useChatStore()
const sidebarOpen = ref(false)
const messageScroll = ref<HTMLElement | null>(null)
const examples = [
  { title: '库存预警', text: '查询库存低于 50 的商品', icon: '01' },
  { title: '客户洞察', text: '统计每个客户的订单数量', icon: '02' },
  { title: '接口检索', text: 'get_orders 接口需要哪些参数？', icon: '03' },
  { title: '关系建模', text: '画出订单、客户、支付表之间的关系', icon: '04' },
]

onMounted(() => store.loadSessions())
watch(
  () => store.messages.map((item) => item.content).join('|'),
  async () => {
    await nextTick()
    if (messageScroll.value) messageScroll.value.scrollTop = messageScroll.value.scrollHeight
  },
)
</script>

<template>
  <main class="chat-layout">
    <SessionSidebar :open="sidebarOpen" @close="sidebarOpen = false" />
    <section class="chat-main">
      <header class="chat-header">
        <button class="mobile-menu" type="button" aria-label="打开会话列表" @click="sidebarOpen = true"><el-icon><Menu /></el-icon></button>
        <div><span>当前工作区</span><h1>{{ store.activeSession?.title || '企业业务智能分析' }}</h1></div>
        <button v-if="store.lastError" type="button" class="retry-button" @click="store.retryLast"><el-icon><RefreshRight /></el-icon>重试</button>
      </header>

      <div ref="messageScroll" class="message-scroll">
        <div v-if="store.loadingMessages" class="page-state">正在读取历史消息...</div>
        <section v-else-if="!store.messages.length" class="welcome-panel">
          <div class="welcome-copy">
            <p class="eyebrow">BUSINESS INSIGHT COMPANION</p>
            <div class="welcome-badge"><el-icon><TrendCharts /></el-icon> 数据与知识，随时待命</div>
            <h2>你好，我是明日香！<br /><span>今天想知道什么？</span></h2>
            <div class="suggestion-grid">
              <button v-for="item in examples" :key="item.title" type="button" @click="store.send(item.text)">
                <span>{{ item.icon }}</span><div><strong>{{ item.title }}</strong><small>{{ item.text }}</small></div>
              </button>
            </div>
          </div>
          <div class="welcome-character"><AnimeGuide /><div class="character-note">别磨蹭，快把问题交给我！<span>✦</span></div></div>
        </section>
        <div v-else class="message-list">
          <MessageBubble v-for="message in store.messages" :key="message.id" :message="message" />
        </div>
      </div>

      <div v-if="store.sending" class="runtime-bar">
        <span class="runtime-pulse"></span>
        <strong>{{ store.streamStatus }}</strong>
        <span v-if="store.currentRoute">路径：{{ store.currentRoute }}</span>
        <span v-if="store.currentTool">工具：{{ store.currentTool }}</span>
      </div>
      <ChatComposer :sending="store.sending" @send="store.send" @cancel="store.cancelStream" />
    </section>
  </main>
</template>
