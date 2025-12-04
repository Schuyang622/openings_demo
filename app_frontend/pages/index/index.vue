<template>
  <view class="openings-page">
    <!-- 顶部导航栏 -->
    <view class="top-nav">
      <view class="nav-left">
        <text class="icon-menu">☰</text>
      </view>
      <view class="search-wrapper">
        <text class="search-icon">🔍</text>
        <input 
          v-model="searchKeyword" 
          class="search-input" 
          placeholder="Search openings..."
          @confirm="handleSearch"
        />
        <text class="filter-icon">⚲</text>
      </view>
      <view class="btn-add" @tap="handlePost">
        <text class="icon-plus">+</text>
      </view>
    </view>

    <!-- 统计信息卡片 -->
    <view class="stats-card">
      <view class="stats-row">
        <view class="stat-box">
          <text class="stat-label">TOTAL LISTINGS</text>
          <text class="stat-number">{{ stats.total_listings }}</text>
        </view>
        <view class="stat-box">
          <text class="stat-label">UPDATED TODAY</text>
          <text class="stat-number">{{ stats.updated_today }}</text>
        </view>
      </view>
      <view class="refresh-info">
        <text class="refresh-label">LAST REFRESH</text>
        <text class="refresh-time">{{ formattedRefreshTime }}</text>
      </view>
    </view>

    <!-- 机会列表 -->
    <view class="openings-list">
      <view 
        v-for="opening in openings" 
        :key="opening.id"
        class="opening-card"
        @tap="handleViewDetail(opening)"
      >
        <!-- 卡片标记 -->
        <view class="card-badge">
          <text class="badge-icon">📌</text>
        </view>

        <!-- 时间戳 -->
        <text class="card-timestamp">{{ formatDateTime(opening.created_at) }}</text>

        <!-- 职位标题 -->
        <text class="card-title">{{ opening.position_title }}</text>

        <!-- 公司信息 -->
        <view class="company-row">
          <text class="company-icon">🏢</text>
          <text class="company-text">{{ opening.company_name }}</text>
        </view>

        <!-- 标签行 -->
        <view class="tags-row">
          <text class="tag-primary" :style="{ background: getTypeColor(opening.type) }">
            {{ getTypeLabel(opening.type).toUpperCase() }}
          </text>
          <text 
            v-for="tag in opening.tags.slice(0, 1)" 
            :key="tag"
            class="tag-secondary"
          >
            {{ tag }}
          </text>
        </view>

        <!-- 位置 -->
        <view class="location-row">
          <text class="location-icon">📍</text>
          <text class="location-text">{{ opening.location }}</text>
        </view>

        <!-- 描述 -->
        <text class="card-description">{{ truncateText(opening.description, 100) }}</text>

        <!-- 联系邮箱 -->
        <view class="email-box">
          <text class="email-text">{{ opening.submission_email }}</text>
        </view>

        <!-- 底部操作栏 -->
        <view class="card-actions">
          <image 
            :src="opening.author.avatar_url || getDefaultAvatar(opening.author.username)" 
            class="author-avatar"
            mode="aspectFill"
          />
          <text class="icon-globe" @tap.stop="handleViewWebsite(opening)">🌐</text>
          <button class="btn-apply" @tap.stop="handleApply(opening)">
            <text class="apply-icon">✈</text>
            <text>Apply</text>
          </button>
        </view>
      </view>

      <!-- 加载更多 -->
      <view v-if="hasMore" class="load-more" @tap="loadMore">
        <text v-if="!loadingMore">Load More</text>
        <text v-else>Loading...</text>
      </view>

      <!-- 加载状态 -->
      <view v-if="loading && openings.length === 0" class="loading">
        <view class="spinner"></view>
        <text>Loading...</text>
      </view>

      <!-- 空状态 -->
      <view v-if="!loading && openings.length === 0" class="empty-state">
        <text class="empty-icon">📭</text>
        <text class="empty-text">No openings found</text>
      </view>
    </view>
  </view>
</template>

<script>
import { openingsAPI } from '@/api/index.js'
import { formatTime, truncateText, getDefaultAvatar, getTypeLabel, getTypeColor } from '@/utils/index.js'

export default {
  data() {
    return {
      stats: {
        total_listings: 0,
        updated_today: 0,
        last_refresh: new Date().toISOString()
      },
      openings: [],
      loading: false,
      loadingMore: false,
      searchKeyword: '',
      currentTab: '',
      currentPage: 1,
      pageSize: 10,
      totalPages: 0,
      tabs: [
        { label: 'All', value: '', count: 0 },
        { label: 'Graduate', value: 'graduate_admission', count: 0 },
        { label: 'Internship', value: 'internship', count: 0 }
      ]
    }
  },

  computed: {
    hasMore() {
      return this.currentPage < this.totalPages
    },
    
    formattedRefreshTime() {
      const date = new Date(this.stats.last_refresh)
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      const year = date.getFullYear()
      const hour = String(date.getHours()).padStart(2, '0')
      const minute = String(date.getMinutes()).padStart(2, '0')
      const second = String(date.getSeconds()).padStart(2, '0')
      const period = date.getHours() >= 12 ? 'PM' : 'AM'
      const hour12 = date.getHours() % 12 || 12
      return `${month}/${day}/${year}, ${hour12}:${minute}:${second} ${period}`
    }
  },

  onLoad() {
    this.loadStats()
    this.loadOpenings()
  },

  onPullDownRefresh() {
    this.currentPage = 1
    this.loadStats()
    this.loadOpenings(true)
  },

  methods: {
    formatTime,
    truncateText,
    getDefaultAvatar,
    getTypeLabel,
    getTypeColor,

    /**
     * 格式化日期时间（卡片时间戳）
     */
    formatDateTime(datetime) {
      if (!datetime) return ''
      const date = new Date(datetime)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      const hour = String(date.getHours()).padStart(2, '0')
      const minute = String(date.getMinutes()).padStart(2, '0')
      return `${year}-${month}-${day} ${hour}:${minute}`
    },

    /**
     * 加载统计数据
     */
    async loadStats() {
      try {
        const response = await openingsAPI.getStats()
        if (response.code === 200) {
          this.stats = response.data
          this.tabs[0].count = response.data.total_listings
        }
      } catch (error) {
        console.error('Failed to load stats:', error)
      }
    },

    /**
     * 加载机会列表
     */
    async loadOpenings(refresh = false) {
      if (refresh) {
        this.loading = true
        this.openings = []
      } else {
        this.loading = this.openings.length === 0
      }

      try {
        const params = {
          page: this.currentPage,
          page_size: this.pageSize,
          sort_by: 'created_at',
          sort_order: 'desc'
        }

        if (this.currentTab) {
          params.type = this.currentTab
        }

        if (this.searchKeyword) {
          params.search = this.searchKeyword
        }

        const response = await openingsAPI.getList(params)
        
        if (response.code === 200) {
          if (refresh) {
            this.openings = response.data.items
          } else {
            this.openings = [...this.openings, ...response.data.items]
          }
          this.totalPages = response.data.total_pages
        }
      } catch (error) {
        console.error('Failed to load openings:', error)
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
        this.loadingMore = false
        if (refresh) {
          uni.stopPullDownRefresh()
        }
      }
    },

    /**
     * 加载更多
     */
    loadMore() {
      if (this.loadingMore || !this.hasMore) return
      
      this.loadingMore = true
      this.currentPage++
      this.loadOpenings()
    },

    /**
     * 标签切换
     */
    handleTabChange(value) {
      this.currentTab = value
      this.currentPage = 1
      this.loadOpenings(true)
    },

    /**
     * 搜索
     */
    handleSearch() {
      this.currentPage = 1
      this.loadOpenings(true)
    },

    /**
     * 点击Post按钮
     */
    handlePost() {
      // 检查是否登录
      const token = uni.getStorageSync('access_token')
      if (!token) {
        uni.showModal({
          title: '提示',
          content: '请先登录',
          success: (res) => {
            if (res.confirm) {
              uni.navigateTo({
                url: '/pages/login/login?redirect=/pages/post/post'
              })
            }
          }
        })
        return
      }

      // 跳转到发布页面
      uni.navigateTo({
        url: '/pages/post/post'
      })
    },

    /**
     * 查看详情
     */
    handleViewDetail(opening) {
      // 记录浏览
      openingsAPI.recordView(opening.id).catch(err => {
        console.error('Record view failed:', err)
      })

      // 跳转到详情页
      uni.navigateTo({
        url: `/pages/detail/detail?id=${opening.id}`
      })
    },

    /**
     * 查看网站
     */
    handleViewWebsite(opening) {
      if (opening.apply_url) {
        // #ifdef H5
        window.open(opening.apply_url, '_blank')
        // #endif
        
        // #ifndef H5
        uni.showModal({
          title: 'Website',
          content: opening.apply_url,
          confirmText: 'Copy',
          success: (res) => {
            if (res.confirm) {
              uni.setClipboardData({
                data: opening.apply_url,
                success: () => {
                  uni.showToast({
                    title: 'Link copied',
                    icon: 'success'
                  })
                }
              })
            }
          }
        })
        // #endif
      }
    },

    /**
     * 申请
     */
    async handleApply(opening) {
      try {
        // 记录点击
        await openingsAPI.recordClick(opening.id)

        // 复制邮箱或打开链接
        if (opening.apply_url) {
          // H5环境直接打开
          // #ifdef H5
          window.open(opening.apply_url, '_blank')
          // #endif
          
          // APP环境
          // #ifndef H5
          uni.showModal({
            title: 'Apply',
            content: opening.apply_url,
            confirmText: 'Copy',
            success: (res) => {
              if (res.confirm) {
                uni.setClipboardData({
                  data: opening.apply_url,
                  success: () => {
                    uni.showToast({
                      title: 'Link copied',
                      icon: 'success'
                    })
                  }
                })
              }
            }
          })
          // #endif
        } else {
          // 复制邮箱
          uni.setClipboardData({
            data: opening.submission_email,
            success: () => {
              uni.showToast({
                title: 'Email copied',
                icon: 'success'
              })
            }
          })
        }
      } catch (error) {
        console.error('Apply failed:', error)
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.openings-page {
  min-height: 100vh;
  background-color: #f5f7fa;
}

// 顶部导航
.top-nav {
  display: flex;
  align-items: center;
  padding: 20rpx 30rpx;
  background: #ffffff;
  gap: 20rpx;

  .nav-left {
    .icon-menu {
      font-size: 48rpx;
      color: #111827;
      line-height: 1;
    }
  }

  .search-wrapper {
    flex: 1;
    display: flex;
    align-items: center;
    padding: 20rpx 30rpx;
    background: #f3f4f6;
    border-radius: 50rpx;
    gap: 16rpx;

    .search-icon {
      font-size: 32rpx;
      color: #9ca3af;
    }

    .search-input {
      flex: 1;
      font-size: 28rpx;
      color: #111827;
    }

    .filter-icon {
      font-size: 32rpx;
      color: #9ca3af;
    }
  }

  .btn-add {
    width: 88rpx;
    height: 88rpx;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #4f7cee;
    border-radius: 24rpx;

    .icon-plus {
      font-size: 48rpx;
      color: #ffffff;
      font-weight: 300;
      line-height: 1;
    }
  }
}

// 统计卡片
.stats-card {
  margin: 0 30rpx 30rpx;
  padding: 40rpx;
  background: #ffffff;
  border-radius: 20rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.05);

  .stats-row {
    display: flex;
    margin-bottom: 32rpx;

    .stat-box {
      flex: 1;

      .stat-label {
        display: block;
        font-size: 22rpx;
        color: #9ca3af;
        font-weight: 600;
        letter-spacing: 0.5rpx;
        margin-bottom: 12rpx;
      }

      .stat-number {
        display: block;
        font-size: 56rpx;
        color: #111827;
        font-weight: 700;
        line-height: 1;
      }
    }
  }

  .refresh-info {
    padding-top: 24rpx;
    border-top: 2rpx solid #f3f4f6;

    .refresh-label {
      display: block;
      font-size: 22rpx;
      color: #9ca3af;
      font-weight: 600;
      letter-spacing: 0.5rpx;
      margin-bottom: 8rpx;
    }

    .refresh-time {
      display: block;
      font-size: 32rpx;
      color: #111827;
      font-weight: 600;
    }
  }
}

// 机会列表
.openings-list {
  padding: 0 30rpx 40rpx;
}

.opening-card {
  position: relative;
  background: #ffffff;
  border-radius: 24rpx;
  padding: 40rpx;
  margin-bottom: 24rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);

  .card-badge {
    position: absolute;
    top: 28rpx;
    right: 28rpx;
    width: 72rpx;
    height: 72rpx;
    background: #ffc0cb;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;

    .badge-icon {
      font-size: 36rpx;
    }
  }

  .card-timestamp {
    display: block;
    font-size: 24rpx;
    color: #9ca3af;
    margin-bottom: 20rpx;
  }

  .card-title {
    display: block;
    font-size: 36rpx;
    font-weight: 700;
    color: #111827;
    line-height: 1.3;
    margin-bottom: 16rpx;
    padding-right: 80rpx;
  }

  .company-row {
    display: flex;
    align-items: center;
    gap: 12rpx;
    margin-bottom: 20rpx;

    .company-icon {
      font-size: 28rpx;
    }

    .company-text {
      font-size: 28rpx;
      color: #374151;
      font-weight: 500;
    }
  }

  .tags-row {
    display: flex;
    flex-wrap: wrap;
    gap: 16rpx;
    margin-bottom: 20rpx;

    .tag-primary {
      padding: 10rpx 24rpx;
      background: #4f7cee;
      color: #ffffff;
      border-radius: 8rpx;
      font-size: 22rpx;
      font-weight: 700;
      letter-spacing: 0.5rpx;
    }

    .tag-secondary {
      padding: 10rpx 24rpx;
      background: #e5e7eb;
      color: #6b7280;
      border-radius: 8rpx;
      font-size: 22rpx;
      font-weight: 600;
    }
  }

  .location-row {
    display: flex;
    align-items: center;
    gap: 8rpx;
    margin-bottom: 20rpx;

    .location-icon {
      font-size: 24rpx;
    }

    .location-text {
      font-size: 24rpx;
      color: #6b7280;
    }
  }

  .card-description {
    display: block;
    font-size: 26rpx;
    color: #6b7280;
    line-height: 1.6;
    margin-bottom: 24rpx;
  }

  .email-box {
    padding: 24rpx 32rpx;
    background: #f9fafb;
    border-radius: 12rpx;
    margin-bottom: 28rpx;
    text-align: center;

    .email-text {
      font-size: 26rpx;
      color: #374151;
      font-weight: 500;
    }
  }

  .card-actions {
    display: flex;
    align-items: center;
    gap: 24rpx;

    .author-avatar {
      width: 68rpx;
      height: 68rpx;
      border-radius: 50%;
    }

    .icon-globe {
      width: 68rpx;
      height: 68rpx;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #f3f4f6;
      border-radius: 50%;
      font-size: 32rpx;
    }

    .btn-apply {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12rpx;
      padding: 24rpx;
      background: #4f7cee;
      color: #ffffff;
      border-radius: 16rpx;
      font-size: 28rpx;
      font-weight: 700;
      border: none;

      &::after {
        border: none;
      }

      .apply-icon {
        font-size: 32rpx;
      }

      text {
        color: #ffffff;
      }
    }
  }
}

// 加载更多
.load-more {
  padding: 40rpx;
  text-align: center;

  text {
    font-size: 26rpx;
    color: #6b7280;
  }
}

// 加载状态
.loading {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 120rpx 60rpx;

  .spinner {
    width: 60rpx;
    height: 60rpx;
    border: 4rpx solid #f3f4f6;
    border-top-color: #2563eb;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }

  text {
    margin-top: 20rpx;
    color: #6b7280;
    font-size: 26rpx;
  }
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

// 空状态
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 120rpx 60rpx;

  .empty-icon {
    font-size: 120rpx;
    margin-bottom: 24rpx;
  }

  .empty-text {
    color: #9ca3af;
    font-size: 28rpx;
  }
}
</style>

