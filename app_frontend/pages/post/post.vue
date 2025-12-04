<template>
  <view class="post-page">
    <!-- 表单容器 -->
    <view class="form-container">
      <view class="form-header">
        <text class="form-title">Post a New Opening</text>
        <text class="form-subtitle">Share opportunities with the community</text>
      </view>

      <view class="form-content">
        <!-- 基本信息 -->
        <view class="form-section">
          <text class="section-title">Basic Information</text>

          <view class="form-group">
            <text class="label">Opening Type *</text>
            <picker 
              mode="selector" 
              :range="typeOptions" 
              range-key="label"
              :value="typeIndex"
              @change="handleTypeChange"
            >
              <view class="picker-view">
                <text :class="['picker-text', { placeholder: typeIndex === -1 }]">
                  {{ typeIndex === -1 ? 'Select type' : typeOptions[typeIndex].label }}
                </text>
                <text class="arrow">▼</text>
              </view>
            </picker>
          </view>

          <view class="form-group">
            <text class="label">Position Title *</text>
            <input 
              v-model="formData.position_title"
              class="input-field"
              placeholder="e.g., PhD Student in Computer Science"
            />
          </view>

          <view class="form-group">
            <text class="label">Company/Institution *</text>
            <input 
              v-model="formData.company_name"
              class="input-field"
              placeholder="e.g., Stanford University"
            />
          </view>

          <view class="form-group">
            <text class="label">Location *</text>
            <input 
              v-model="formData.location"
              class="input-field"
              placeholder="e.g., Remote, San Francisco, CA"
            />
          </view>
        </view>

        <!-- 详细描述 -->
        <view class="form-section">
          <text class="section-title">Description</text>

          <view class="form-group">
            <text class="label">Description *</text>
            <textarea 
              v-model="formData.description"
              class="textarea-field"
              placeholder="Provide a detailed description of the opportunity..."
              :maxlength="2000"
              :show-confirm-bar="false"
            />
            <text class="char-count">{{ formData.description.length }}/2000</text>
          </view>

          <view class="form-group">
            <text class="label">Requirements</text>
            <textarea 
              v-model="formData.requirements"
              class="textarea-field"
              placeholder="List the requirements..."
              :maxlength="1000"
              :show-confirm-bar="false"
            />
          </view>
        </view>

        <!-- 申请信息 -->
        <view class="form-section">
          <text class="section-title">Application</text>

          <view class="form-group">
            <text class="label">Application URL</text>
            <input 
              v-model="formData.apply_url"
              class="input-field"
              placeholder="https://..."
            />
          </view>

          <view class="form-group">
            <text class="label">Submission Email *</text>
            <input 
              v-model="formData.submission_email"
              class="input-field"
              type="text"
              placeholder="contact@example.com"
            />
          </view>

          <view class="form-group">
            <text class="label">Deadline</text>
            <picker 
              mode="date" 
              :value="formData.deadline"
              @change="handleDeadlineChange"
            >
              <view class="picker-view">
                <text :class="['picker-text', { placeholder: !formData.deadline }]">
                  {{ formData.deadline || 'Select deadline' }}
                </text>
                <text class="arrow">📅</text>
              </view>
            </picker>
          </view>
        </view>

        <!-- 标签 -->
        <view class="form-section">
          <text class="section-title">Tags</text>

          <view class="form-group">
            <text class="label">Add Tags</text>
            <view class="tag-input-wrapper">
              <input 
                v-model="currentTag"
                class="tag-input"
                placeholder="Type and press enter"
                @confirm="handleAddTag"
              />
              <button class="btn-add-tag" @tap="handleAddTag">Add</button>
            </view>
          </view>

          <view class="tags-display" v-if="formData.tags.length">
            <view 
              v-for="(tag, index) in formData.tags" 
              :key="index"
              class="tag-item"
            >
              <text>{{ tag }}</text>
              <text class="tag-remove" @tap="handleRemoveTag(index)">×</text>
            </view>
          </view>
        </view>

        <!-- 薪资范围 -->
        <view class="form-section">
          <text class="section-title">Salary (Optional)</text>

          <view class="salary-row">
            <view class="form-group flex-1">
              <text class="label">Min</text>
              <input 
                v-model.number="formData.salary_min"
                class="input-field"
                type="number"
                placeholder="0"
              />
            </view>

            <text class="salary-separator">-</text>

            <view class="form-group flex-1">
              <text class="label">Max</text>
              <input 
                v-model.number="formData.salary_max"
                class="input-field"
                type="number"
                placeholder="0"
              />
            </view>
          </view>

          <view class="form-group">
            <text class="label">Currency</text>
            <picker 
              mode="selector" 
              :range="currencyOptions"
              :value="currencyIndex"
              @change="handleCurrencyChange"
            >
              <view class="picker-view">
                <text class="picker-text">
                  {{ currencyOptions[currencyIndex] }}
                </text>
                <text class="arrow">▼</text>
              </view>
            </picker>
          </view>
        </view>

        <!-- 提交按钮 -->
        <view class="form-actions">
          <button 
            class="btn-submit" 
            :disabled="submitting"
            @tap="handleSubmit"
          >
            <text v-if="!submitting">Submit Opening</text>
            <text v-else>Submitting...</text>
          </button>

          <button class="btn-cancel" @tap="handleCancel">
            <text>Cancel</text>
          </button>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { openingsAPI } from '@/api/index.js'

export default {
  data() {
    return {
      formData: {
        type: '',
        position_title: '',
        company_name: '',
        location: '',
        description: '',
        requirements: '',
        apply_url: '',
        submission_email: '',
        deadline: '',
        tags: [],
        salary_min: null,
        salary_max: null,
        salary_currency: 'USD'
      },
      typeOptions: [
        { label: 'Graduate Admission', value: 'graduate_admission' },
        { label: 'Internship', value: 'internship' },
        { label: 'Full-time', value: 'full_time' },
        { label: 'Postdoc', value: 'postdoc' }
      ],
      typeIndex: -1,
      currencyOptions: ['USD', 'CNY', 'EUR', 'GBP'],
      currencyIndex: 0,
      currentTag: '',
      submitting: false
    }
  },

  methods: {
    /**
     * 类型选择
     */
    handleTypeChange(e) {
      this.typeIndex = e.detail.value
      this.formData.type = this.typeOptions[this.typeIndex].value
    },

    /**
     * 截止日期选择
     */
    handleDeadlineChange(e) {
      this.formData.deadline = e.detail.value
    },

    /**
     * 货币选择
     */
    handleCurrencyChange(e) {
      this.currencyIndex = e.detail.value
      this.formData.salary_currency = this.currencyOptions[this.currencyIndex]
    },

    /**
     * 添加标签
     */
    handleAddTag() {
      const tag = this.currentTag.trim()
      if (!tag) return

      if (this.formData.tags.length >= 10) {
        uni.showToast({
          title: '最多添加10个标签',
          icon: 'none'
        })
        return
      }

      if (this.formData.tags.includes(tag)) {
        uni.showToast({
          title: '标签已存在',
          icon: 'none'
        })
        return
      }

      this.formData.tags.push(tag)
      this.currentTag = ''
    },

    /**
     * 移除标签
     */
    handleRemoveTag(index) {
      this.formData.tags.splice(index, 1)
    },

    /**
     * 验证表单
     */
    validateForm() {
      if (!this.formData.type) {
        uni.showToast({
          title: '请选择机会类型',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.position_title) {
        uni.showToast({
          title: '请输入职位标题',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.company_name) {
        uni.showToast({
          title: '请输入公司/机构名称',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.location) {
        uni.showToast({
          title: '请输入位置',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.description) {
        uni.showToast({
          title: '请输入描述',
          icon: 'none'
        })
        return false
      }

      if (!this.formData.submission_email) {
        uni.showToast({
          title: '请输入提交邮箱',
          icon: 'none'
        })
        return false
      }

      // 验证邮箱格式
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
      if (!emailRegex.test(this.formData.submission_email)) {
        uni.showToast({
          title: '邮箱格式不正确',
          icon: 'none'
        })
        return false
      }

      return true
    },

    /**
     * 提交表单
     */
    async handleSubmit() {
      if (!this.validateForm()) return

      this.submitting = true

      try {
        // 构建提交数据
        const submitData = {
          ...this.formData
        }

        // 处理可选字段
        if (!submitData.requirements) delete submitData.requirements
        if (!submitData.apply_url) delete submitData.apply_url
        if (!submitData.deadline) delete submitData.deadline
        if (!submitData.salary_min) delete submitData.salary_min
        if (!submitData.salary_max) delete submitData.salary_max

        const response = await openingsAPI.submit(submitData)

        if (response.code === 200) {
          uni.showToast({
            title: '提交成功',
            icon: 'success'
          })

          // 延迟返回
          setTimeout(() => {
            uni.navigateBack()
          }, 1500)
        }
      } catch (error) {
        console.error('Submit failed:', error)
        // 错误提示已在API层处理
      } finally {
        this.submitting = false
      }
    },

    /**
     * 取消
     */
    handleCancel() {
      uni.showModal({
        title: '提示',
        content: '确定要取消吗？未保存的内容将丢失',
        success: (res) => {
          if (res.confirm) {
            uni.navigateBack()
          }
        }
      })
    }
  }
}
</script>

<style lang="scss" scoped>
.post-page {
  min-height: 100vh;
  background-color: #f5f7fa;
  padding-bottom: 40rpx;
}

.form-container {
  background: #ffffff;
  margin: 20rpx 30rpx;
  border-radius: 16rpx;
  overflow: hidden;
}

.form-header {
  padding: 48rpx 40rpx 32rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

  .form-title {
    display: block;
    font-size: 40rpx;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 12rpx;
  }

  .form-subtitle {
    display: block;
    font-size: 26rpx;
    color: rgba(255, 255, 255, 0.9);
  }
}

.form-content {
  padding: 40rpx;
}

.form-section {
  margin-bottom: 48rpx;

  .section-title {
    display: block;
    font-size: 32rpx;
    font-weight: 700;
    color: #111827;
    margin-bottom: 32rpx;
    padding-bottom: 16rpx;
    border-bottom: 3rpx solid #2563eb;
  }
}

.form-group {
  margin-bottom: 32rpx;

  .label {
    display: block;
    font-size: 26rpx;
    font-weight: 600;
    color: #374151;
    margin-bottom: 16rpx;
  }

  .input-field,
  .textarea-field {
    width: 100%;
    padding: 24rpx;
    background: #f9fafb;
    border: 2rpx solid #e5e7eb;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #111827;
    box-sizing: border-box;

    &:focus {
      background: #ffffff;
      border-color: #2563eb;
    }
  }

  .textarea-field {
    min-height: 240rpx;
    line-height: 1.6;
  }

  .char-count {
    display: block;
    text-align: right;
    margin-top: 8rpx;
    font-size: 22rpx;
    color: #9ca3af;
  }

  .picker-view {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 24rpx;
    background: #f9fafb;
    border: 2rpx solid #e5e7eb;
    border-radius: 12rpx;

    .picker-text {
      font-size: 28rpx;
      color: #111827;

      &.placeholder {
        color: #9ca3af;
      }
    }

    .arrow {
      font-size: 20rpx;
      color: #9ca3af;
    }
  }
}

// 标签输入
.tag-input-wrapper {
  display: flex;
  gap: 16rpx;

  .tag-input {
    flex: 1;
    padding: 24rpx;
    background: #f9fafb;
    border: 2rpx solid #e5e7eb;
    border-radius: 12rpx;
    font-size: 28rpx;
  }

  .btn-add-tag {
    padding: 24rpx 32rpx;
    background: #2563eb;
    color: #ffffff;
    border-radius: 12rpx;
    font-size: 26rpx;
    font-weight: 600;
    border: none;

    &::after {
      border: none;
    }
  }
}

.tags-display {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
  margin-top: 20rpx;

  .tag-item {
    display: flex;
    align-items: center;
    gap: 12rpx;
    padding: 12rpx 24rpx;
    background: #eff6ff;
    color: #2563eb;
    border-radius: 8rpx;
    font-size: 24rpx;
    font-weight: 500;

    .tag-remove {
      font-size: 32rpx;
      color: #6b7280;
      cursor: pointer;
    }
  }
}

// 薪资行
.salary-row {
  display: flex;
  align-items: flex-end;
  gap: 20rpx;

  .flex-1 {
    flex: 1;
  }

  .salary-separator {
    font-size: 32rpx;
    color: #9ca3af;
    padding-bottom: 24rpx;
  }
}

// 操作按钮
.form-actions {
  margin-top: 60rpx;
  display: flex;
  flex-direction: column;
  gap: 20rpx;

  .btn-submit {
    width: 100%;
    padding: 32rpx;
    background: #2563eb;
    color: #ffffff;
    border-radius: 16rpx;
    font-size: 32rpx;
    font-weight: 600;
    border: none;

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

  .btn-cancel {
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
</style>

