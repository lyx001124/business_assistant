<script setup lang="ts">
import { DataAnalysis, Document, ChatDotRound } from '@element-plus/icons-vue'
import { useHealth } from '@/composables/useHealth'

const { health, checking, refresh } = useHealth()
</script>

<template>
  <header class="topbar">
    <RouterLink to="/" class="brand">
      <span class="brand-mark"><el-icon><DataAnalysis /></el-icon></span>
      <span>
        <strong>Stone</strong>
        <small>Business Intelligence Agent</small>
      </span>
    </RouterLink>
    <nav class="main-nav" aria-label="主导航">
      <RouterLink to="/"><el-icon><ChatDotRound /></el-icon>业务助手</RouterLink>
      <RouterLink to="/documents"><el-icon><Document /></el-icon>知识文档</RouterLink>
    </nav>
    <button class="health-pill" type="button" @click="refresh" :title="checking ? '检查中' : '点击刷新状态'">
      <span :class="['health-dot', health?.status || 'offline']"></span>
      {{ checking ? '检查中' : health?.status === 'healthy' ? '服务正常' : health?.status === 'degraded' ? '部分降级' : '后端离线' }}
    </button>
  </header>
</template>

