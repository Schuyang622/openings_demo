/**
 * API服务配置
 * 目的：封装所有后端API请求
 */
import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: '/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    // 如果有token，添加到请求头
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

/**
 * 机会相关API
 */
export const openingsAPI = {
  // 获取统计数据
  getStats() {
    return api.get('/openings/stats')
  },

  // 获取机会列表
  getList(params) {
    return api.get('/openings', { params })
  },

  // 获取机会详情
  getDetail(id) {
    return api.get(`/openings/${id}`)
  },

  // 记录浏览
  recordView(id) {
    return api.post(`/openings/${id}/view`)
  },

  // 记录点击
  recordClick(id) {
    return api.post(`/openings/${id}/click`)
  },

  // 提交新机会
  submit(data) {
    return api.post('/openings/submit', data)
  }
}

/**
 * 用户认证API
 */
export const authAPI = {
  // 登录
  login(credentials) {
    return api.post('/auth/login', credentials)
  },

  // 注册
  register(userData) {
    return api.post('/auth/register', userData)
  },

  // 获取当前用户信息
  getCurrentUser() {
    return api.get('/auth/me')
  }
}

export default api

