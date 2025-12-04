/**
 * 工具函数
 */

/**
 * 格式化时间
 */
export const formatTime = (datetime) => {
  if (!datetime) return ''
  
  const date = new Date(datetime)
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  const hour = String(date.getHours()).padStart(2, '0')
  const minute = String(date.getMinutes()).padStart(2, '0')
  
  return `${year}-${month}-${day} ${hour}:${minute}`
}

/**
 * 截断文本
 */
export const truncateText = (text, maxLength) => {
  if (!text) return ''
  if (text.length <= maxLength) return text
  return text.substring(0, maxLength) + '...'
}

/**
 * 获取默认头像
 */
export const getDefaultAvatar = (username) => {
  return `https://api.dicebear.com/7.x/avataaars/svg?seed=${username}`
}

/**
 * 检查是否登录
 */
export const isLoggedIn = () => {
  const token = uni.getStorageSync('access_token')
  return !!token
}

/**
 * 获取机会类型标签
 */
export const getTypeLabel = (type) => {
  const typeMap = {
    'graduate_admission': 'Graduate Admission',
    'internship': 'Internship',
    'full_time': 'Full-time',
    'postdoc': 'Postdoc'
  }
  return typeMap[type] || type
}

/**
 * 获取机会类型颜色
 */
export const getTypeColor = (type) => {
  const colorMap = {
    'graduate_admission': '#16a34a',
    'internship': '#2563eb',
    'full_time': '#dc2626',
    'postdoc': '#9333ea'
  }
  return colorMap[type] || '#6b7280'
}

