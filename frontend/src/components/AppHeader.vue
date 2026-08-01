<script setup lang="ts">
import { Document, ChatDotRound, MagicStick } from '@element-plus/icons-vue'
import { useHealth } from '@/composables/useHealth'

const { health, checking, refresh } = useHealth()
</script>

<template>
  <header class="topbar">
    <RouterLink to="/" class="brand">
      <span class="brand-mark"><el-icon><MagicStick /></el-icon><i></i></span>
      <span>
        <strong>Stone <em>AI</em></strong>
        <small>与明日香一起洞察业务</small>
      </span>
    </RouterLink>
    <nav class="main-nav" aria-label="主导航">
      <RouterLink to="/"><el-icon><ChatDotRound /></el-icon>业务助手</RouterLink>
      <RouterLink to="/documents"><el-icon><Document /></el-icon>知识文档</RouterLink>
    </nav>
    <button class="health-pill" type="button" @click="refresh" :title="checking ? '检查中' : '点击刷新状态'">
      <span :class="['health-dot', health?.status || 'offline']"></span>
      {{ checking ? '连接中' : health?.status === 'healthy' ? '明日香在线' : health?.status === 'degraded' ? '部分服务休息中' : '暂时离线' }}
    </button>
  </header>
</template>
