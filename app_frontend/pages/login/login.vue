<template>
  <view class="login-page">
    <!-- Logo和标题 -->
    <view class="header">
      <view class="logo">🎓</view>
      <text class="title">Welcome to Openings</text>
      <text class="subtitle">Sign in to post opportunities</text>
    </view>

    <!-- 登录表单 -->
    <view class="login-form">
      <view class="form-group">
        <view class="input-wrapper">
          <text class="input-icon">👤</text>
          <input 
            v-model="formData.username"
            class="input-field"
            type="text"
            placeholder="Username"
            placeholder-class="placeholder"
          />
        </view>
      </view>

      <view class="form-group">
        <view class="input-wrapper">
          <text class="input-icon">🔒</text>
          <input 
            v-model="formData.password"
            class="input-field"
            type="password"
            placeholder="Password"
            placeholder-class="placeholder"
          />
        </view>
      </view>

      <button 
        class="btn-login" 
        :disabled="loading"
        @tap="handleLogin"
      >
        <text v-if="!loading">Sign In</text>
        <text v-else>Signing in...</text>
      </button>

      <view class="divider">
        <text>Or continue as guest</text>
      </view>

      <button class="btn-guest" @tap="handleGuestLogin">
        <text>Browse Openings</text>
      </button>
    </view>

    <!-- 底部提示 -->
    <view class="footer">
      <text class="hint">Default admin account:</text>
      <text class="hint">Username: admin / Password: admin123</text>
    </view>
  </view>
</template>

<script>
import { authAPI } from '@/api/index.js'

export default {
  data() {
    return {
      formData: {
        username: '',
        password: ''
      },
      loading: false,
      redirectUrl: ''
    }
  },

  onLoad(options) {
    // 获取重定向URL
    if (options.redirect) {
      this.redirectUrl = decodeURIComponent(options.redirect)
    }
  },

  methods: {
    /**
     * 验证表单
     */
    validateForm() {
      if (!this.formData.username) {
        uni.showToast({
          title: '请输入用户名',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.password) {
        uni.showToast({
          title: '请输入密码',
          icon: 'none'
        })
        return false
      }

      return true
    },

    /**
     * 登录
     */
    async handleLogin() {
      if (!this.validateForm()) return

      this.loading = true

      try {
        const response = await authAPI.login({
          username: this.formData.username,
          password: this.formData.password
        })

        if (response.code === 200) {
          // 保存token
          uni.setStorageSync('access_token', response.data.access_token)
          uni.setStorageSync('user_info', response.data.user)

          uni.showToast({
            title: '登录成功',
            icon: 'success'
          })

          // 延迟跳转
          setTimeout(() => {
            if (this.redirectUrl) {
              uni.redirectTo({
                url: this.redirectUrl
              })
            } else {
              uni.switchTab({
                url: '/pages/index/index'
              })
            }
          }, 1500)
        }
      } catch (error) {
        console.error('Login failed:', error)
        // 错误提示已在API层处理
      } finally {
        this.loading = false
      }
    },

    /**
     * 游客模式
     */
    handleGuestLogin() {
      uni.switchTab({
        url: '/pages/index/index'
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 60rpx 60rpx 120rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

// 头部
.header {
  text-align: center;
  margin-bottom: 80rpx;

  .logo {
    font-size: 120rpx;
    margin-bottom: 32rpx;
  }

  .title {
    display: block;
    font-size: 48rpx;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 16rpx;
  }

  .subtitle {
    display: block;
    font-size: 28rpx;
    color: rgba(255, 255, 255, 0.8);
  }
}

// 表单
.login-form {
  background: #ffffff;
  border-radius: 24rpx;
  padding: 60rpx 48rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.2);

  .form-group {
    margin-bottom: 32rpx;

    .input-wrapper {
      display: flex;
      align-items: center;
      padding: 28rpx 32rpx;
      background: #f9fafb;
      border: 2rpx solid #e5e7eb;
      border-radius: 16rpx;
      transition: all 0.3s;

      &:focus-within {
        background: #ffffff;
        border-color: #2563eb;
      }

      .input-icon {
        font-size: 32rpx;
        margin-right: 20rpx;
      }

      .input-field {
        flex: 1;
        font-size: 28rpx;
        color: #111827;
      }

      .placeholder {
        color: #9ca3af;
      }
    }
  }

  .btn-login {
    width: 100%;
    padding: 32rpx;
    background: #2563eb;
    color: #ffffff;
    border-radius: 16rpx;
    font-size: 32rpx;
    font-weight: 600;
    border: none;
    margin-bottom: 32rpx;

    &::after {
      border: none;
    }

    &[disabled] {
      opacity: 0.6;
    }

    text {
      color: #ffffff;
    }
  }

  .divider {
    position: relative;
    text-align: center;
    margin: 40rpx 0;

    &::before,
    &::after {
      content: '';
      position: absolute;
      top: 50%;
      width: 35%;
      height: 2rpx;
      background: #e5e7eb;
    }

    &::before {
      left: 0;
    }

    &::after {
      right: 0;
    }

    text {
      font-size: 24rpx;
      color: #9ca3af;
      background: #ffffff;
      padding: 0 20rpx;
    }
  }

  .btn-guest {
    width: 100%;
    padding: 32rpx;
    background: #ffffff;
    color: #6b7280;
    border: 2rpx solid #e5e7eb;
    border-radius: 16rpx;
    font-size: 28rpx;
    font-weight: 600;

    &::after {
      border: none;
    }

    text {
      color: #6b7280;
    }
  }
}

// 底部
.footer {
  margin-top: 60rpx;
  text-align: center;

  .hint {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.7);
    line-height: 1.6;
  }
}
</style>

