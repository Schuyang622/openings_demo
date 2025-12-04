<template>
  <view class="detail-page">
    <!-- 加载状态 -->
    <view v-if="loading" class="loading">
      <view class="spinner"></view>
      <text>Loading...</text>
    </view>

    <!-- 详情内容 -->
    <view v-else-if="opening" class="detail-content">
      <!-- 顶部卡片 -->
      <view class="header-card">
        <view class="type-badge" :style="{ background: getTypeColor(opening.type) }">
          {{ getTypeLabel(opening.type) }}
        </view>
        
        <text class="position-title">{{ opening.position_title }}</text>
        
        <view class="company-info">
          <text class="icon">🏢</text>
          <text class="text">{{ opening.company_name }}</text>
        </view>

        <view class="meta-row">
          <view class="meta-item">
            <text class="icon">📍</text>
            <text class="text">{{ opening.location }}</text>
          </view>
          <view class="meta-item">
            <text class="icon">⏰</text>
            <text class="text">{{ formatTime(opening.created_at) }}</text>
          </view>
        </view>

        <view class="stats-row">
          <view class="stat-item">
            <text class="icon">👁️</text>
            <text class="value">{{ opening.view_count }}</text>
          </view>
          <view class="stat-item">
            <text class="icon">🔗</text>
            <text class="value">{{ opening.click_count }}</text>
          </view>
        </view>
      </view>

      <!-- 标签 -->
      <view class="tags-section" v-if="opening.tags && opening.tags.length">
        <text 
          v-for="tag in opening.tags" 
          :key="tag"
          class="tag"
        >
          {{ tag }}
        </text>
      </view>

      <!-- 描述 -->
      <view class="section">
        <text class="section-title">Description</text>
        <text class="section-text">{{ opening.description }}</text>
      </view>

      <!-- 要求 -->
      <view class="section" v-if="opening.requirements">
        <text class="section-title">Requirements</text>
        <text class="section-text">{{ opening.requirements }}</text>
      </view>

      <!-- 薪资 -->
      <view class="section" v-if="opening.salary_min || opening.salary_max">
        <text class="section-title">Salary</text>
        <view class="salary-info">
          <text class="icon">💰</text>
          <text class="text">
            {{ opening.salary_currency }} {{ opening.salary_min || '0' }} - {{ opening.salary_max || 'Negotiable' }}
          </text>
        </view>
      </view>

      <!-- 申请信息 -->
      <view class="section">
        <text class="section-title">Application</text>
        <view class="application-info">
          <view class="info-item" v-if="opening.submission_email">
            <text class="icon">📧</text>
            <text class="text">{{ opening.submission_email }}</text>
          </view>
          <view class="info-item" v-if="opening.deadline">
            <text class="icon">📅</text>
            <text class="text">Deadline: {{ opening.deadline }}</text>
          </view>
        </view>
      </view>

      <!-- 作者信息 -->
      <view class="author-card" v-if="opening.author">
        <image 
          :src="opening.author.avatar_url || getDefaultAvatar(opening.author.username)" 
          class="avatar"
          mode="aspectFill"
        />
        <view class="author-info">
          <text class="username">@{{ opening.author.username }}</text>
          <text class="email">{{ opening.author.email }}</text>
        </view>
      </view>

      <!-- 底部按钮 -->
      <view class="action-buttons">
        <button class="btn-apply" @tap="handleApply">
          <text>Apply Now</text>
        </button>
        <button class="btn-share" @tap="handleShare">
          <text>Share</text>
        </button>
      </view>
    </view>

    <!-- 错误状态 -->
    <view v-else class="empty-state">
      <text class="empty-icon">😕</text>
      <text class="empty-text">Opening not found</text>
      <button class="btn-back" @tap="handleBack">
        <text>Go Back</text>
      </button>
    </view>
  </view>
</template>

<script>
import { openingsAPI } from '@/api/index.js'
import { formatTime, getDefaultAvatar, getTypeLabel, getTypeColor } from '@/utils/index.js'

export default {
  data() {
    return {
      opening: null,
      loading: false,
      openingId: null
    }
  },

  onLoad(options) {
    if (options.id) {
      this.openingId = options.id
      this.loadOpening()
    }
  },

  methods: {
    formatTime,
    getDefaultAvatar,
    getTypeLabel,
    getTypeColor,

    /**
     * 加载机会详情
     */
    async loadOpening() {
      this.loading = true

      try {
        const response = await openingsAPI.getDetail(this.openingId)
        
        if (response.code === 200) {
          this.opening = response.data
        }
      } catch (error) {
        console.error('Failed to load opening:', error)
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },

    /**
     * 申请
     */
    async handleApply() {
      if (!this.opening) return

      try {
        // 记录点击
        await openingsAPI.recordClick(this.opening.id)

        // 如果有申请链接，打开链接
        if (this.opening.apply_url) {
          // H5环境
          // #ifdef H5
          window.open(this.opening.apply_url, '_blank')
          // #endif
          
          // APP环境
          // #ifndef H5
          uni.showModal({
            title: 'Application URL',
            content: this.opening.apply_url,
            confirmText: 'Copy',
            success: (res) => {
              if (res.confirm) {
                uni.setClipboardData({
                  data: this.opening.apply_url,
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
        } else if (this.opening.submission_email) {
          // 复制邮箱
          uni.setClipboardData({
            data: this.opening.submission_email,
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
    },

    /**
     * 分享
     */
    handleShare() {
      uni.showActionSheet({
        itemList: ['Copy Link', 'Share to WeChat'],
        success: (res) => {
          if (res.tapIndex === 0) {
            // 复制链接
            const url = `${window.location.origin}/#/pages/detail/detail?id=${this.openingId}`
            uni.setClipboardData({
              data: url,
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
    },

    /**
     * 返回
     */
    handleBack() {
      uni.navigateBack()
    }
  }
}
</script>

<style lang="scss" scoped>
.detail-page {
  min-height: 100vh;
  background-color: #f5f7fa;
}

.detail-content {
  padding: 20rpx 30rpx 40rpx;
}

// 顶部卡片
.header-card {
  background: #ffffff;
  border-radius: 16rpx;
  padding: 40rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.08);

  .type-badge {
    display: inline-block;
    padding: 8rpx 20rpx;
    color: #ffffff;
    border-radius: 8rpx;
    font-size: 22rpx;
    font-weight: 600;
    margin-bottom: 20rpx;
  }

  .position-title {
    display: block;
    font-size: 40rpx;
    font-weight: 700;
    color: #111827;
    line-height: 1.4;
    margin-bottom: 20rpx;
  }

  .company-info {
    display: flex;
    align-items: center;
    gap: 12rpx;
    margin-bottom: 20rpx;

    .icon {
      font-size: 28rpx;
    }

    .text {
      font-size: 28rpx;
      color: #6b7280;
      font-weight: 500;
    }
  }

  .meta-row {
    display: flex;
    gap: 32rpx;
    margin-bottom: 24rpx;

    .meta-item {
      display: flex;
      align-items: center;
      gap: 8rpx;

      .icon {
        font-size: 24rpx;
      }

      .text {
        font-size: 24rpx;
        color: #9ca3af;
      }
    }
  }

  .stats-row {
    display: flex;
    gap: 40rpx;
    padding-top: 24rpx;
    border-top: 2rpx solid #f3f4f6;

    .stat-item {
      display: flex;
      align-items: center;
      gap: 12rpx;

      .icon {
        font-size: 28rpx;
      }

      .value {
        font-size: 28rpx;
        font-weight: 600;
        color: #374151;
      }
    }
  }
}

// 标签区域
.tags-section {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
  background: #ffffff;
  border-radius: 16rpx;
  padding: 32rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.08);

  .tag {
    padding: 12rpx 24rpx;
    background: #eff6ff;
    color: #2563eb;
    border-radius: 8rpx;
    font-size: 24rpx;
    font-weight: 500;
  }
}

// 内容区块
.section {
  background: #ffffff;
  border-radius: 16rpx;
  padding: 40rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.08);

  .section-title {
    display: block;
    font-size: 32rpx;
    font-weight: 700;
    color: #111827;
    margin-bottom: 24rpx;
    padding-bottom: 16rpx;
    border-bottom: 3rpx solid #2563eb;
  }

  .section-text {
    display: block;
    font-size: 28rpx;
    color: #374151;
    line-height: 1.8;
    white-space: pre-wrap;
  }

  .salary-info,
  .info-item {
    display: flex;
    align-items: center;
    gap: 12rpx;
    margin-bottom: 16rpx;

    &:last-child {
      margin-bottom: 0;
    }

    .icon {
      font-size: 28rpx;
    }

    .text {
      font-size: 28rpx;
      color: #374151;
    }
  }
}

// 作者卡片
.author-card {
  display: flex;
  align-items: center;
  gap: 24rpx;
  background: #ffffff;
  border-radius: 16rpx;
  padding: 32rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.08);

  .avatar {
    width: 80rpx;
    height: 80rpx;
    border-radius: 50%;
  }

  .author-info {
    flex: 1;

    .username {
      display: block;
      font-size: 28rpx;
      font-weight: 600;
      color: #111827;
      margin-bottom: 8rpx;
    }

    .email {
      display: block;
      font-size: 24rpx;
      color: #6b7280;
    }
  }
}

// 操作按钮
.action-buttons {
  display: flex;
  gap: 20rpx;
  margin-top: 40rpx;

  button {
    flex: 1;
    padding: 32rpx;
    border-radius: 16rpx;
    font-size: 28rpx;
    font-weight: 600;
    border: none;

    &::after {
      border: none;
    }
  }

  .btn-apply {
    background: #2563eb;

    text {
      color: #ffffff;
    }
  }

  .btn-share {
    background: #ffffff;
    border: 2rpx solid #e5e7eb;

    text {
      color: #6b7280;
    }
  }
}

// 加载和空状态（复用全局样式）
.loading,
.empty-state {
  padding: 200rpx 60rpx;
}

.btn-back {
  margin-top: 40rpx;
  padding: 24rpx 48rpx;
  background: #2563eb;
  color: #ffffff;
  border-radius: 12rpx;
  font-size: 28rpx;
  border: none;

  &::after {
    border: none;
  }

  text {
    color: #ffffff;
  }
}
</style>

