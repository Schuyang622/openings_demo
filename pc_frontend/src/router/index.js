import { createRouter, createWebHistory } from 'vue-router'
import OpeningsView from '../views/OpeningsView.vue'
import PostOpeningView from '../views/PostOpeningView.vue'
import LoginView from '../views/LoginView.vue'

const routes = [
  {
    path: '/',
    name: 'openings',
    component: OpeningsView
  },
  {
    path: '/post',
    name: 'post-opening',
    component: PostOpeningView,
    meta: { requiresAuth: true }
  },
  {
    path: '/login',
    name: 'login',
    component: LoginView
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫：检查是否需要认证
router.beforeEach((to, from, next) => {
  if (to.meta.requiresAuth) {
    const token = localStorage.getItem('access_token')
    if (!token) {
      // 保存原始路径，登录后跳转回来
      next({
        path: '/login',
        query: { redirect: to.fullPath }
      })
      return
    }
  }
  next()
})

export default router

