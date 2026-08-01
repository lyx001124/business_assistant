<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { businessApi } from '@/api/business'
import { errorMessage } from '@/api/http'

const router = useRouter()
const email = ref('admin@example.com')
const password = ref('change-me')
const loading = ref(false)

async function submit() {
  loading.value = true
  try {
    await businessApi.login(email.value, password.value)
    await router.replace('/')
  } catch (error) {
    ElMessage.error(errorMessage(error))
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="login-page">
    <form class="login-card" @submit.prevent="submit">
      <p class="eyebrow">STONE BUSINESS ASSISTANT</p>
      <h1>登录工作区</h1>
      <p>启用认证后，您的会话和文档权限将与账号绑定。</p>
      <label>邮箱<input v-model="email" type="email" autocomplete="email" required /></label>
      <label>密码<input v-model="password" type="password" autocomplete="current-password" required /></label>
      <button type="submit" :disabled="loading">{{ loading ? '登录中...' : '进入工作区' }}</button>
    </form>
  </main>
</template>
