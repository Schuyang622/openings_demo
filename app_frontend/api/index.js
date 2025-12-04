/**
 * API配置和封装
 * 目的：统一管理所有后端API请求
 * 功能：
 *   - 请求拦截器（添加token）
 *   - 响应拦截器（统一处理）
 *   - 错误处理
 */

// API基础配置
// 直接使用完整URL，依赖后端CORS配置
const BASE_URL = 'http://192.168.0.152:8000/api/v1'

/**
 * 统一请求方法
 */
const request = (options) => {
  return new Promise((resolve, reject) => {
    // 获取token
    const token = uni.getStorageSync('access_token')
    
    // 构建请求配置
    const config = {
      url: BASE_URL + options.url,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'Content-Type': 'application/json',
        ...options.header
      },
      timeout: 10000
    }
    
    // 添加token
    if (token) {
      config.header.Authorization = `Bearer ${token}`
    }
    
    // 发送请求
    uni.request({
      ...config,
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else if (res.statusCode === 401) {
          // token过期，清除并跳转登录
          uni.removeStorageSync('access_token')
          uni.showToast({
            title: '请先登录',
            icon: 'none'
          })
          setTimeout(() => {
            uni.navigateTo({
              url: '/pages/login/login'
            })
          }, 1500)
          reject(res.data)
        } else {
          uni.showToast({
            title: res.data.message || '请求失败',
            icon: 'none'
          })
          reject(res.data)
        }
      },
      fail: (err) => {
        console.error('请求失败:', err)
        uni.showToast({
          title: '网络错误',
          icon: 'none'
        })
        reject(err)
      }
    })
  })
}

/**
 * 机会相关API
 */
export const openingsAPI = {
  // 获取统计数据
  getStats() {
    return request({
      url: '/openings/stats'
    })
  },
  
  // 获取机会列表
  getList(params) {
    return request({
      url: '/openings',
      data: params
    })
  },
  
  // 获取机会详情
  getDetail(id) {
    return request({
      url: `/openings/${id}`
    })
  },
  
  // 记录浏览
  recordView(id) {
    return request({
      url: `/openings/${id}/view`,
      method: 'POST'
    })
  },
  
  // 记录点击
  recordClick(id) {
    return request({
      url: `/openings/${id}/click`,
      method: 'POST'
    })
  },
  
  // 提交新机会
  submit(data) {
    return request({
      url: '/openings/submit',
      method: 'POST',
      data
    })
  }
}

/**
 * 用户认证API
 */
export const authAPI = {
  // 登录
  login(credentials) {
    return request({
      url: '/auth/login',
      method: 'POST',
      data: credentials
    })
  },
  
  // 注册
  register(userData) {
    return request({
      url: '/auth/register',
      method: 'POST',
      data: userData
    })
  },
  
  // 获取当前用户信息
  getCurrentUser() {
    return request({
      url: '/auth/me'
    })
  }
}

export default {
  openingsAPI,
  authAPI
}

