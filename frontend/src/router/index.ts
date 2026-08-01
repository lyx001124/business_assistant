import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '@/views/LoginView.vue'
export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'chat', component: () => import('@/views/ChatView.vue') },
    { path: '/documents', name: 'documents', component: () => import('@/views/DocumentsView.vue') },
    { path: '/login', name: 'login', component: LoginView },
  ],
})
