<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { Collection, Refresh, Search } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { businessApi } from '@/api/business'
import { errorMessage } from '@/api/http'
import type { DocumentInfo, SearchResult } from '@/api/types'

const documents = ref<DocumentInfo[]>([])
const results = ref<SearchResult[]>([])
const query = ref('')
const loading = ref(false)
const indexing = ref(false)

async function loadDocuments() {
  loading.value = true
  try {
    documents.value = await businessApi.documents()
  } catch (error) {
    ElMessage.error(errorMessage(error))
  } finally {
    loading.value = false
  }
}

async function reindex() {
  indexing.value = true
  try {
    const result = await businessApi.reindex()
    ElMessage.success(`索引完成：${result.files} 个文件，${result.chunks} 个片段`)
    await loadDocuments()
  } catch (error) {
    ElMessage.error(errorMessage(error))
  } finally {
    indexing.value = false
  }
}

async function search() {
  if (!query.value.trim()) return
  loading.value = true
  try {
    results.value = await businessApi.searchDocuments(query.value.trim())
  } catch (error) {
    ElMessage.error(errorMessage(error))
  } finally {
    loading.value = false
  }
}

onMounted(loadDocuments)
</script>

<template>
  <main class="documents-page">
    <section class="documents-hero">
      <div><p class="eyebrow">CHROMA KNOWLEDGE BASE</p><h1>API 与业务知识文档</h1><p>检查已索引来源，重建本地文档索引，并验证语义检索结果及引用来源。</p></div>
      <button class="primary-action" type="button" :disabled="indexing" @click="reindex"><el-icon><Refresh /></el-icon>{{ indexing ? '正在重建' : '重建索引' }}</button>
    </section>
    <section class="document-search-card">
      <form @submit.prevent="search">
        <el-icon><Search /></el-icon><input v-model="query" placeholder="例如：get_orders 接口有哪些参数？" /><button type="submit">检索</button>
      </form>
      <div v-if="results.length" class="search-results">
        <article v-for="result in results" :key="`${result.metadata.source}-${result.score}`">
          <header><span>{{ result.metadata.method || result.metadata.doc_type || 'DOC' }}</span><strong>{{ result.metadata.source }}</strong><small>相关度 {{ Math.round(result.score * 100) }}%</small></header>
          <p>{{ result.content }}</p>
          <footer><code v-if="result.metadata.path">{{ result.metadata.path }}</code><span>{{ result.metadata.permission }}</span></footer>
        </article>
      </div>
    </section>
    <section class="document-list-card">
      <header><div><el-icon><Collection /></el-icon><h2>索引来源</h2></div><span>{{ documents.length }} 个文档</span></header>
      <div v-if="loading" class="page-state">正在加载...</div>
      <div v-else-if="!documents.length" class="page-state">索引为空，请点击“重建索引”。</div>
      <div v-else class="document-grid">
        <article v-for="document in documents" :key="document.source">
          <span class="doc-kind">{{ document.method || 'DOC' }}</span>
          <div><strong>{{ document.source }}</strong><code v-if="document.path">{{ document.path }}</code><small>{{ document.permission || 'business.read' }}</small></div>
        </article>
      </div>
    </section>
  </main>
</template>

