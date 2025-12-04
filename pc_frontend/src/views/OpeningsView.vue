<template>
  <div class="openings-view">
    <!-- 顶部导航栏 -->
    <header class="header">
      <div class="container">
        <div class="header-left">
          <div class="logo">
            <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
              <rect width="32" height="32" rx="8" fill="#2563eb"/>
              <path d="M12 10h8M12 16h8M12 22h5" stroke="white" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <h1>Openings</h1>
          </div>
        </div>
        
        <div class="header-center">
          <div class="search-box">
            <svg class="search-icon" width="20" height="20" viewBox="0 0 20 20" fill="none">
              <circle cx="9" cy="9" r="6" stroke="currentColor" stroke-width="2"/>
              <path d="M14 14l4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            <input 
              v-model="searchKeyword" 
              type="text" 
              placeholder="Search openings..."
              @input="handleSearch"
            />
          </div>
        </div>

        <div class="header-right">
          <button class="btn-post" @click="handlePost">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            Post
          </button>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="main-content">
      <div class="container">
        <!-- 统计数据 -->
        <div class="stats-bar">
          <div class="stat-item">
            <div class="stat-label">TOTAL LISTINGS</div>
            <div class="stat-value">{{ stats.total_listings }}</div>
          </div>
          <div class="stat-item">
            <div class="stat-label">UPDATED TODAY</div>
            <div class="stat-value">{{ stats.updated_today }}</div>
          </div>
          <div class="stat-item">
            <div class="stat-label">LAST REFRESH</div>
            <div class="stat-value">{{ formattedRefreshTime }}</div>
          </div>
        </div>

        <!-- 筛选栏 -->
        <div class="filter-bar">
          <div class="filter-tabs">
            <button 
              v-for="tab in tabs" 
              :key="tab.value"
              :class="['tab-btn', { active: currentTab === tab.value }]"
              @click="handleTabChange(tab.value)"
            >
              {{ tab.label }}
              <span class="badge">{{ tab.count }}</span>
            </button>
          </div>

          <div class="filter-dropdown">
            <select v-model="sortBy" @change="handleSortChange" class="select-box">
              <option value="created_at">Time</option>
              <option value="view_count">Views</option>
              <option value="company_name">Company</option>
            </select>
          </div>
        </div>

        <!-- 机会列表表格 -->
        <div class="openings-table-wrapper">
          <table class="openings-table">
            <thead>
              <tr>
                <th class="col-position">POSITION</th>
                <th class="col-location">LOCATION</th>
                <th class="col-description">DESCRIPTION</th>
                <th class="col-email">SUBMISSION EMAIL</th>
                <th class="col-publisher">PUBLISHER</th>
                <th class="col-time" @click="toggleSort">
                  TIME 
                  <span class="sort-icon">{{ sortOrder === 'desc' ? '↓' : '↑' }}</span>
                </th>
                <th class="col-source">SOURCE</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="opening in openings" :key="opening.id" class="opening-row">
                <!-- Position -->
                <td class="col-position">
                  <div class="position-info">
                    <div class="position-title">{{ opening.position_title }}</div>
                    <div class="company-info">
                      <svg width="14" height="14" viewBox="0 0 14 14" fill="currentColor">
                        <rect x="2" y="3" width="10" height="9" rx="1" stroke="currentColor" fill="none"/>
                        <path d="M5 3V2a1 1 0 011-1h2a1 1 0 011 1v1"/>
                      </svg>
                      <span>{{ opening.company_name }}</span>
                    </div>
                    <div class="tags">
                      <span v-for="tag in opening.tags" :key="tag" class="tag">{{ tag }}</span>
                    </div>
                  </div>
                </td>

                <!-- Location -->
                <td class="col-location">
                  <div class="location-info">
                    <svg width="14" height="14" viewBox="0 0 14 14" fill="currentColor">
                      <path d="M7 2a4 4 0 00-4 4c0 3 4 6 4 6s4-3 4-6a4 4 0 00-4-4z"/>
                      <circle cx="7" cy="6" r="1.5" fill="white"/>
                    </svg>
                    <span>{{ opening.location }}</span>
                  </div>
                </td>

                <!-- Description -->
                <td class="col-description">
                  <div class="description-text">
                    {{ truncateText(opening.description, 150) }}
                  </div>
                </td>

                <!-- Email -->
                <td class="col-email">
                  <a :href="`mailto:${opening.submission_email}`" class="email-link">
                    {{ opening.submission_email }}
                  </a>
                </td>

                <!-- Publisher -->
                <td class="col-publisher">
                  <div class="publisher-info">
                    <img 
                      :src="opening.author.avatar_url || getDefaultAvatar(opening.author.username)" 
                      :alt="opening.author.username"
                      class="avatar"
                    />
                  </div>
                </td>

                <!-- Time -->
                <td class="col-time">
                  <div class="time-info">{{ formatTime(opening.created_at) }}</div>
                </td>

                <!-- Source -->
                <td class="col-source">
                  <div class="source-info">
                    <button 
                      class="btn-apply" 
                      @click="handleApply(opening)"
                    >
                      <svg width="14" height="14" viewBox="0 0 14 14" fill="none">
                        <path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                      </svg>
                      Apply
                    </button>
                    <div class="source-platform">{{ opening.source_platform || 'Direct' }}</div>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>

          <!-- 加载状态 -->
          <div v-if="loading" class="loading">
            <div class="spinner"></div>
            <p>Loading...</p>
          </div>

          <!-- 空状态 -->
          <div v-if="!loading && openings.length === 0" class="empty-state">
            <svg width="64" height="64" viewBox="0 0 64 64" fill="none">
              <circle cx="32" cy="32" r="30" stroke="#e5e7eb" stroke-width="2"/>
              <path d="M32 20v16M32 44v4" stroke="#9ca3af" stroke-width="3" stroke-linecap="round"/>
            </svg>
            <p>No openings found</p>
          </div>
        </div>

        <!-- 分页 -->
        <div v-if="totalPages > 1" class="pagination">
          <button 
            :disabled="currentPage === 1" 
            @click="handlePageChange(currentPage - 1)"
            class="page-btn"
          >
            Previous
          </button>
          <span class="page-info">Page {{ currentPage }} of {{ totalPages }}</span>
          <button 
            :disabled="currentPage === totalPages" 
            @click="handlePageChange(currentPage + 1)"
            class="page-btn"
          >
            Next
          </button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { openingsAPI } from '@/api'
import dayjs from 'dayjs'

// 路由
const router = useRouter()

// 响应式数据
const stats = ref({
  total_listings: 0,
  updated_today: 0,
  last_refresh: new Date().toISOString()
})

const openings = ref([])
const loading = ref(false)
const searchKeyword = ref('')
const currentTab = ref('')
const sortBy = ref('created_at')
const sortOrder = ref('desc')
const currentPage = ref(1)
const pageSize = ref(15)
const totalPages = ref(0)

// 标签页配置
const tabs = ref([
  { label: 'All', value: '', count: 0 },
  { label: 'Graduate Admission', value: 'graduate_admission', count: 0 },
  { label: 'Internships', value: 'internship', count: 0 }
])

// 计算属性
const formattedRefreshTime = computed(() => {
  return dayjs(stats.value.last_refresh).format('MM/DD/YYYY, h:mm:ss A')
})

// 方法
const loadStats = async () => {
  try {
    const response = await openingsAPI.getStats()
    if (response.code === 200) {
      stats.value = response.data
      // 更新标签页计数
      tabs.value[0].count = response.data.total_listings
    }
  } catch (error) {
    console.error('Failed to load stats:', error)
  }
}

const loadOpenings = async () => {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      sort_by: sortBy.value,
      sort_order: sortOrder.value
    }

    if (currentTab.value) {
      params.type = currentTab.value
    }

    if (searchKeyword.value) {
      params.search = searchKeyword.value
    }

    const response = await openingsAPI.getList(params)
    if (response.code === 200) {
      openings.value = response.data.items
      totalPages.value = response.data.total_pages
      
      // 更新标签页计数
      updateTabCounts(response.data.items)
    }
  } catch (error) {
    console.error('Failed to load openings:', error)
  } finally {
    loading.value = false
  }
}

const updateTabCounts = (items) => {
  // 这里简化处理，实际应该从API获取各类型的总数
  const graduateCount = items.filter(item => item.type === 'graduate_admission').length
  const internshipCount = items.filter(item => item.type === 'internship').length
  
  tabs.value[1].count = graduateCount
  tabs.value[2].count = internshipCount
}

const handleTabChange = (value) => {
  currentTab.value = value
  currentPage.value = 1
  loadOpenings()
}

const handleSearch = () => {
  currentPage.value = 1
  loadOpenings()
}

const handleSortChange = () => {
  loadOpenings()
}

const toggleSort = () => {
  sortOrder.value = sortOrder.value === 'desc' ? 'asc' : 'desc'
  loadOpenings()
}

const handlePageChange = (page) => {
  currentPage.value = page
  loadOpenings()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

const handlePost = () => {
  router.push('/post')
}

const handleApply = async (opening) => {
  // 记录点击
  try {
    await openingsAPI.recordClick(opening.id)
  } catch (error) {
    console.error('Failed to record click:', error)
  }

  // 打开申请链接
  if (opening.apply_url) {
    window.open(opening.apply_url, '_blank')
  } else {
    window.location.href = `mailto:${opening.submission_email}`
  }
}

const truncateText = (text, maxLength) => {
  if (!text) return ''
  if (text.length <= maxLength) return text
  return text.substring(0, maxLength) + '...'
}

const formatTime = (datetime) => {
  return dayjs(datetime).format('YYYY-MM-DD HH:mm')
}

const getDefaultAvatar = (username) => {
  // 生成默认头像（使用DiceBear API）
  return `https://api.dicebear.com/7.x/avataaars/svg?seed=${username}`
}

// 生命周期
onMounted(() => {
  loadStats()
  loadOpenings()
})

// 监听搜索关键词
watch(searchKeyword, () => {
  // 防抖处理
  const timer = setTimeout(() => {
    handleSearch()
  }, 500)
  
  return () => clearTimeout(timer)
})
</script>

<style lang="scss" scoped>
.openings-view {
  min-height: 100vh;
  background-color: #f5f7fa;
}

// 头部样式
.header {
  background: white;
  border-bottom: 1px solid #e5e7eb;
  padding: 1rem 0;
  position: sticky;
  top: 0;
  z-index: 100;

  .container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 0 2rem;
    display: flex;
    align-items: center;
    gap: 2rem;
  }

  .header-left {
    .logo {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      
      h1 {
        font-size: 1.5rem;
        font-weight: 700;
        color: #111827;
        margin: 0;
      }
    }
  }

  .header-center {
    flex: 1;
    max-width: 600px;

    .search-box {
      position: relative;
      
      .search-icon {
        position: absolute;
        left: 1rem;
        top: 50%;
        transform: translateY(-50%);
        color: #9ca3af;
      }

      input {
        width: 100%;
        padding: 0.75rem 1rem 0.75rem 3rem;
        border: 1px solid #e5e7eb;
        border-radius: 0.5rem;
        font-size: 0.875rem;
        transition: all 0.2s;

        &:focus {
          outline: none;
          border-color: #2563eb;
          box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
        }
      }
    }
  }

  .header-right {
    .btn-post {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.75rem 1.5rem;
      background: #2563eb;
      color: white;
      border: none;
      border-radius: 0.5rem;
      font-weight: 600;
      font-size: 0.875rem;
      cursor: pointer;
      transition: all 0.2s;

      &:hover {
        background: #1d4ed8;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
      }
    }
  }
}

// 主内容区
.main-content {
  padding: 2rem 0;

  .container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 0 2rem;
  }
}

// 统计栏
.stats-bar {
  display: flex;
  gap: 3rem;
  margin-bottom: 2rem;

  .stat-item {
    .stat-label {
      font-size: 0.75rem;
      font-weight: 600;
      color: #6b7280;
      letter-spacing: 0.05em;
      margin-bottom: 0.5rem;
    }

    .stat-value {
      font-size: 1.5rem;
      font-weight: 700;
      color: #111827;
    }
  }
}

// 筛选栏
.filter-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;

  .filter-tabs {
    display: flex;
    gap: 0.5rem;

    .tab-btn {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.625rem 1rem;
      background: white;
      border: 1px solid #e5e7eb;
      border-radius: 0.5rem;
      font-size: 0.875rem;
      font-weight: 500;
      color: #6b7280;
      cursor: pointer;
      transition: all 0.2s;

      .badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 1.5rem;
        height: 1.5rem;
        padding: 0 0.375rem;
        background: #f3f4f6;
        border-radius: 0.75rem;
        font-size: 0.75rem;
        font-weight: 600;
        color: #6b7280;
      }

      &.active {
        background: #2563eb;
        border-color: #2563eb;
        color: white;

        .badge {
          background: rgba(255, 255, 255, 0.2);
          color: white;
        }
      }

      &:hover:not(.active) {
        border-color: #d1d5db;
        background: #f9fafb;
      }
    }
  }

  .filter-dropdown {
    .select-box {
      padding: 0.625rem 2.5rem 0.625rem 1rem;
      background: white;
      border: 1px solid #e5e7eb;
      border-radius: 0.5rem;
      font-size: 0.875rem;
      color: #374151;
      cursor: pointer;
      appearance: none;
      background-image: url("data:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1.5L6 6.5L11 1.5' stroke='%236B7280' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");
      background-repeat: no-repeat;
      background-position: right 0.75rem center;

      &:focus {
        outline: none;
        border-color: #2563eb;
      }
    }
  }
}

// 表格样式
.openings-table-wrapper {
  background: white;
  border-radius: 0.75rem;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.openings-table {
  width: 100%;
  border-collapse: collapse;

  thead {
    background: #1f2937;
    color: white;

    th {
      padding: 1rem;
      text-align: left;
      font-size: 0.75rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      white-space: nowrap;

      &.col-time {
        cursor: pointer;
        user-select: none;

        .sort-icon {
          margin-left: 0.25rem;
        }

        &:hover {
          background: #374151;
        }
      }
    }
  }

  tbody {
    tr {
      border-bottom: 1px solid #f3f4f6;
      transition: background 0.2s;

      &:hover {
        background: #f9fafb;
      }

      &:last-child {
        border-bottom: none;
      }
    }

    td {
      padding: 1.25rem 1rem;
      font-size: 0.875rem;
      color: #374151;
      vertical-align: top;
    }
  }

  .col-position {
    width: 20%;
    
    .position-info {
      .position-title {
        font-weight: 600;
        color: #111827;
        margin-bottom: 0.5rem;
      }

      .company-info {
        display: flex;
        align-items: center;
        gap: 0.375rem;
        color: #6b7280;
        font-size: 0.8125rem;
        margin-bottom: 0.5rem;
      }

      .tags {
        display: flex;
        flex-wrap: wrap;
        gap: 0.375rem;

        .tag {
          padding: 0.25rem 0.625rem;
          background: #eff6ff;
          color: #2563eb;
          border-radius: 0.25rem;
          font-size: 0.75rem;
          font-weight: 500;

          &:nth-child(2) {
            background: #f0fdf4;
            color: #16a34a;
          }
        }
      }
    }
  }

  .col-location {
    width: 12%;

    .location-info {
      display: flex;
      align-items: center;
      gap: 0.375rem;
      color: #6b7280;
    }
  }

  .col-description {
    width: 28%;

    .description-text {
      line-height: 1.5;
      color: #6b7280;
    }
  }

  .col-email {
    width: 15%;

    .email-link {
      color: #2563eb;
      text-decoration: none;
      word-break: break-all;

      &:hover {
        text-decoration: underline;
      }
    }
  }

  .col-publisher {
    width: 8%;

    .publisher-info {
      .avatar {
        width: 2.5rem;
        height: 2.5rem;
        border-radius: 50%;
        object-fit: cover;
      }
    }
  }

  .col-time {
    width: 10%;

    .time-info {
      color: #6b7280;
      font-size: 0.8125rem;
    }
  }

  .col-source {
    width: 10%;

    .source-info {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;

      .btn-apply {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.375rem;
        padding: 0.5rem 1rem;
        background: #2563eb;
        color: white;
        border: none;
        border-radius: 0.375rem;
        font-size: 0.8125rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.2s;

        &:hover {
          background: #1d4ed8;
          transform: translateY(-1px);
        }
      }

      .source-platform {
        font-size: 0.75rem;
        color: #9ca3af;
        text-align: center;
      }
    }
  }
}

// 加载状态
.loading {
  padding: 4rem;
  text-align: center;

  .spinner {
    width: 3rem;
    height: 3rem;
    margin: 0 auto 1rem;
    border: 3px solid #f3f4f6;
    border-top-color: #2563eb;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }

  p {
    color: #6b7280;
  }
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

// 空状态
.empty-state {
  padding: 4rem;
  text-align: center;

  svg {
    margin-bottom: 1rem;
  }

  p {
    color: #6b7280;
    font-size: 1rem;
  }
}

// 分页
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  margin-top: 2rem;
  padding: 1rem;

  .page-btn {
    padding: 0.5rem 1rem;
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 0.375rem;
    font-size: 0.875rem;
    color: #374151;
    cursor: pointer;
    transition: all 0.2s;

    &:hover:not(:disabled) {
      border-color: #2563eb;
      color: #2563eb;
    }

    &:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }
  }

  .page-info {
    color: #6b7280;
    font-size: 0.875rem;
  }
}
</style>

