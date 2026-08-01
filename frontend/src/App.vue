<script setup lang="ts">
import AppHeader from '@/components/AppHeader.vue'
import { onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
function requireAuth() { void router.push('/login') }
onMounted(() => window.addEventListener('business-assistant:auth-required', requireAuth))
onUnmounted(() => window.removeEventListener('business-assistant:auth-required', requireAuth))
</script>

<template>
  <div class="app-shell">
    <AppHeader />
    <RouterView />
  </div>
</template>
