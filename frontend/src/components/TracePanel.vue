<script setup lang="ts">
import { ArrowDown, Connection } from '@element-plus/icons-vue'
import { ref } from 'vue'
import type { Trace } from '@/api/types'

defineProps<{ trace: Trace }>()
const expanded = ref(false)

const routeLabels: Record<string, string> = {
  meta: '能力说明', api_docs: 'API 文档', database: '业务数据库', web: '网页搜索', diagram: '关系图', supervisor: '智能调度',
}
</script>

<template>
  <section class="trace-panel">
    <button type="button" @click="expanded = !expanded">
      <span><el-icon><Connection /></el-icon>执行轨迹 · {{ routeLabels[trace.route || ''] || trace.route || '已完成' }}</span>
      <el-icon :class="{ rotated: expanded }"><ArrowDown /></el-icon>
    </button>
    <div v-if="expanded" class="trace-content">
      <div v-if="trace.agents_used?.length" class="agent-tags">
        <span v-for="agent in trace.agents_used" :key="agent">{{ agent }}</span>
      </div>
      <ol>
        <li v-for="(step, index) in trace.steps || []" :key="`${step.type}-${index}`">
          <i></i><div><strong>{{ step.title }}</strong><small v-if="step.detail">{{ step.detail }}</small></div>
        </li>
      </ol>
    </div>
  </section>
</template>

