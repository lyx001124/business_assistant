import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { ElIcon } from 'element-plus'
import 'element-plus/es/components/icon/style/css'
import 'element-plus/es/components/message/style/css'
import App from './App.vue'
import router from './router'
import './styles/global.css'

createApp(App).component('ElIcon', ElIcon).use(createPinia()).use(router).mount('#app')
