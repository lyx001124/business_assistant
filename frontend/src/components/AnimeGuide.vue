<script setup lang="ts">
defineProps<{ compact?: boolean }>()
</script>

<template>
  <div :class="['anime-guide photo-guide', { compact }]" aria-label="明日香，Stone 业务助手">
    <span class="guide-spark spark-one">✦</span>
    <span class="guide-spark spark-two">●</span>
    <div class="photo-frame">
      <img src="/asuka.png" alt="明日香动画角色立绘" />
    </div>
    <div v-if="!compact" class="guide-status"><i></i> 明日香在线</div>
  </div>
</template>
