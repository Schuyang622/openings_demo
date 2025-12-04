<template>
  <div class="post-opening-view">
    <!-- 顶部导航 -->
    <header class="header">
      <div class="container">
        <button class="btn-back" @click="handleBack">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M12 4l-8 8 8 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
          </svg>
          Back
        </button>
        <h1>Post a New Opening</h1>
      </div>
    </header>

    <!-- 表单内容 -->
    <main class="main-content">
      <div class="container">
        <form @submit.prevent="handleSubmit" class="opening-form">
          <!-- 基本信息 -->
          <section class="form-section">
            <h2 class="section-title">Basic Information</h2>
            
            <div class="form-group">
              <label class="required">Position Title</label>
              <input 
                v-model="formData.position_title" 
                type="text" 
                placeholder="e.g., AI/ML Intern, Ph.D. in Computer Science"
                maxlength="200"
                required
              />
              <span class="field-hint">Maximum 200 characters</span>
            </div>

            <div class="form-group">
              <label class="required">Company / Institution Name</label>
              <input 
                v-model="formData.company_name" 
                type="text" 
                placeholder="e.g., Google, MIT, Stanford University"
                maxlength="200"
                required
              />
            </div>

            <div class="form-group">
              <label class="required">Type</label>
              <select v-model="formData.type" required>
                <option value="">Select type...</option>
                <option value="graduate_admission">Graduate Admission (Ph.D., Master's)</option>
                <option value="internship">Internship</option>
                <option value="full_time">Full-time Position</option>
                <option value="postdoc">Postdoc Position</option>
              </select>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label class="required">Location</label>
                <input 
                  v-model="formData.location" 
                  type="text" 
                  placeholder="e.g., Tokyo, Japan"
                  maxlength="200"
                  required
                />
              </div>

              <div class="form-group">
                <label class="checkbox-label">
                  <input 
                    v-model="formData.remote_allowed" 
                    type="checkbox"
                  />
                  Remote work allowed
                </label>
              </div>
            </div>
          </section>

          <!-- 详细描述 -->
          <section class="form-section">
            <h2 class="section-title">Description</h2>
            
            <div class="form-group">
              <label class="required">Position Description</label>
              <textarea 
                v-model="formData.description" 
                placeholder="Provide a detailed description of the position, responsibilities, and what you're looking for..."
                rows="8"
                maxlength="2000"
                required
              ></textarea>
              <span class="field-hint">{{ formData.description.length }} / 2000 characters</span>
            </div>

            <div class="form-group">
              <label>Requirements (Optional)</label>
              <textarea 
                v-model="formData.requirements" 
                placeholder="List the qualifications, skills, or experience required..."
                rows="5"
              ></textarea>
            </div>
          </section>

          <!-- 申请信息 -->
          <section class="form-section">
            <h2 class="section-title">Application Information</h2>
            
            <div class="form-group">
              <label class="required">Submission Email</label>
              <input 
                v-model="formData.submission_email" 
                type="email" 
                placeholder="applications@company.com"
                required
              />
              <span class="field-hint">Candidates will send their applications to this email</span>
            </div>

            <div class="form-group">
              <label>Application URL (Optional)</label>
              <input 
                v-model="formData.apply_url" 
                type="url" 
                placeholder="https://company.com/careers/apply"
              />
              <span class="field-hint">Direct link to application page</span>
            </div>

            <div class="form-group">
              <label>Company/Personal Homepage (Optional)</label>
              <input 
                v-model="formData.author_company_page" 
                type="url" 
                placeholder="https://company.com or https://yourwebsite.com"
              />
            </div>

            <div class="form-group">
              <label>Source Platform (Optional)</label>
              <input 
                v-model="formData.source_platform" 
                type="text" 
                placeholder="e.g., LinkedIn, Indeed, Company Website"
                maxlength="50"
              />
            </div>
          </section>

          <!-- 分类标签 -->
          <section class="form-section">
            <h2 class="section-title">Categories & Tags</h2>
            
            <div class="form-group" v-if="formData.type === 'graduate_admission'">
              <label>Research Field (for Academic Positions)</label>
              <input 
                v-model="formData.research_field" 
                type="text" 
                placeholder="e.g., NLP, Computer Vision, Machine Learning"
                maxlength="100"
              />
            </div>

            <div class="form-group" v-if="formData.type === 'internship' || formData.type === 'full_time'">
              <label>Funding Stage (for Startup Positions)</label>
              <select v-model="formData.funding_stage">
                <option value="">Select funding stage...</option>
                <option value="Seed">Seed</option>
                <option value="Series A">Series A</option>
                <option value="Series B">Series B</option>
                <option value="Series C">Series C</option>
                <option value="Series D+">Series D+</option>
                <option value="Public">Public Company</option>
              </select>
            </div>

            <div class="form-group">
              <label>Tags (Optional)</label>
              <div class="tags-input">
                <div class="tags-list">
                  <span v-for="(tag, index) in formData.tags" :key="index" class="tag">
                    {{ tag }}
                    <button type="button" @click="removeTag(index)" class="tag-remove">×</button>
                  </span>
                </div>
                <input 
                  v-model="newTag" 
                  type="text" 
                  placeholder="Add tags (press Enter)"
                  @keydown.enter.prevent="addTag"
                  maxlength="20"
                />
              </div>
              <span class="field-hint">Press Enter to add tags (e.g., AI, Remote, Full-time)</span>
            </div>
          </section>

          <!-- 提交按钮 -->
          <div class="form-actions">
            <button type="button" @click="handleCancel" class="btn-cancel">
              Cancel
            </button>
            <button type="submit" :disabled="submitting" class="btn-submit">
              <span v-if="submitting" class="spinner"></span>
              {{ submitting ? 'Submitting...' : 'Submit Opening' }}
            </button>
          </div>

          <!-- 错误提示 -->
          <div v-if="errorMessage" class="error-message">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor">
              <circle cx="10" cy="10" r="9" stroke="currentColor" fill="none" stroke-width="2"/>
              <path d="M10 6v5M10 14v1"/>
            </svg>
            {{ errorMessage }}
          </div>

          <!-- 成功提示 -->
          <div v-if="successMessage" class="success-message">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <circle cx="10" cy="10" r="9" stroke="currentColor" stroke-width="2"/>
              <path d="M6 10l3 3 5-6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            {{ successMessage }}
          </div>
        </form>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { openingsAPI } from '@/api'

const router = useRouter()

// 表单数据
const formData = reactive({
  position_title: '',
  company_name: '',
  type: '',
  location: '',
  remote_allowed: false,
  description: '',
  requirements: '',
  submission_email: '',
  apply_url: '',
  source_platform: '',
  author_company_page: '',
  tags: [],
  research_field: '',
  funding_stage: ''
})

// 状态
const submitting = ref(false)
const errorMessage = ref('')
const successMessage = ref('')
const newTag = ref('')

/**
 * 添加标签
 */
const addTag = () => {
  const tag = newTag.value.trim()
  if (tag && !formData.tags.includes(tag)) {
    if (formData.tags.length < 5) {
      formData.tags.push(tag)
      newTag.value = ''
    } else {
      errorMessage.value = 'Maximum 5 tags allowed'
      setTimeout(() => errorMessage.value = '', 3000)
    }
  }
}

/**
 * 移除标签
 */
const removeTag = (index) => {
  formData.tags.splice(index, 1)
}

/**
 * 提交表单
 */
const handleSubmit = async () => {
  // 清除之前的消息
  errorMessage.value = ''
  successMessage.value = ''

  // 检查是否登录
  const token = localStorage.getItem('access_token')
  if (!token) {
    errorMessage.value = 'Please login first to submit an opening'
    setTimeout(() => {
      router.push('/login')
    }, 2000)
    return
  }

  submitting.value = true

  try {
    // 准备提交数据
    const submitData = {
      position_title: formData.position_title,
      company_name: formData.company_name,
      type: formData.type,
      location: formData.location,
      remote_allowed: formData.remote_allowed,
      description: formData.description,
      requirements: formData.requirements || null,
      submission_email: formData.submission_email,
      apply_url: formData.apply_url || null,
      source_platform: formData.source_platform || null,
      author_company_page: formData.author_company_page || null,
      tags: formData.tags.length > 0 ? formData.tags : null,
      research_field: formData.research_field || null,
      funding_stage: formData.funding_stage || null
    }

    // 调用API
    const response = await openingsAPI.submit(submitData)

    if (response.code === 200) {
      successMessage.value = 'Opening submitted successfully! Waiting for review...'
      
      // 2秒后跳转回列表页
      setTimeout(() => {
        router.push('/')
      }, 2000)
    }
  } catch (error) {
    console.error('Submit error:', error)
    
    if (error.response) {
      if (error.response.status === 401) {
        errorMessage.value = 'Authentication failed. Please login again.'
        setTimeout(() => router.push('/login'), 2000)
      } else if (error.response.status === 400) {
        errorMessage.value = error.response.data.detail || 'Invalid form data. Please check all fields.'
      } else {
        errorMessage.value = 'Failed to submit opening. Please try again.'
      }
    } else {
      errorMessage.value = 'Network error. Please check your connection and try again.'
    }
  } finally {
    submitting.value = false
  }
}

/**
 * 返回
 */
const handleBack = () => {
  if (confirm('Are you sure you want to leave? Your changes will be lost.')) {
    router.push('/')
  }
}

/**
 * 取消
 */
const handleCancel = () => {
  handleBack()
}
</script>

<style lang="scss" scoped>
.post-opening-view {
  min-height: 100vh;
  background-color: #f5f7fa;
}

// 头部
.header {
  background: white;
  border-bottom: 1px solid #e5e7eb;
  padding: 1.5rem 0;
  position: sticky;
  top: 0;
  z-index: 100;

  .container {
    max-width: 900px;
    margin: 0 auto;
    padding: 0 2rem;
    display: flex;
    align-items: center;
    gap: 1.5rem;
  }

  .btn-back {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 0.5rem;
    color: #6b7280;
    font-size: 0.875rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.2s;

    &:hover {
      border-color: #d1d5db;
      background: #f9fafb;
    }
  }

  h1 {
    font-size: 1.5rem;
    font-weight: 700;
    color: #111827;
    margin: 0;
  }
}

// 主内容
.main-content {
  padding: 2rem 0 4rem;

  .container {
    max-width: 900px;
    margin: 0 auto;
    padding: 0 2rem;
  }
}

// 表单
.opening-form {
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.form-section {
  padding: 2rem;
  border-bottom: 1px solid #f3f4f6;

  &:last-of-type {
    border-bottom: none;
  }

  .section-title {
    font-size: 1.125rem;
    font-weight: 700;
    color: #111827;
    margin: 0 0 1.5rem;
  }
}

.form-row {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 1.5rem;
}

.form-group {
  margin-bottom: 1.5rem;

  &:last-child {
    margin-bottom: 0;
  }

  label {
    display: block;
    font-size: 0.875rem;
    font-weight: 600;
    color: #374151;
    margin-bottom: 0.5rem;

    &.required::after {
      content: '*';
      color: #ef4444;
      margin-left: 0.25rem;
    }

    &.checkbox-label {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      font-weight: 500;
      cursor: pointer;

      input[type="checkbox"] {
        width: 1.125rem;
        height: 1.125rem;
        cursor: pointer;
      }
    }
  }

  input[type="text"],
  input[type="email"],
  input[type="url"],
  select,
  textarea {
    width: 100%;
    padding: 0.75rem;
    border: 1px solid #e5e7eb;
    border-radius: 0.5rem;
    font-size: 0.875rem;
    font-family: inherit;
    transition: all 0.2s;

    &:focus {
      outline: none;
      border-color: #2563eb;
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }

    &::placeholder {
      color: #9ca3af;
    }
  }

  textarea {
    resize: vertical;
    min-height: 100px;
    line-height: 1.5;
  }

  select {
    cursor: pointer;
    appearance: none;
    background-image: url("data:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1.5L6 6.5L11 1.5' stroke='%236B7280' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 0.75rem center;
    padding-right: 2.5rem;
  }

  .field-hint {
    display: block;
    margin-top: 0.375rem;
    font-size: 0.75rem;
    color: #6b7280;
  }
}

// 标签输入
.tags-input {
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
  padding: 0.5rem;
  transition: all 0.2s;

  &:focus-within {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
  }

  .tags-list {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.5rem;

    .tag {
      display: inline-flex;
      align-items: center;
      gap: 0.375rem;
      padding: 0.375rem 0.75rem;
      background: #eff6ff;
      color: #2563eb;
      border-radius: 0.375rem;
      font-size: 0.8125rem;
      font-weight: 500;

      .tag-remove {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 1.125rem;
        height: 1.125rem;
        background: none;
        border: none;
        color: #2563eb;
        font-size: 1.125rem;
        font-weight: 700;
        line-height: 1;
        cursor: pointer;
        transition: all 0.2s;

        &:hover {
          color: #1d4ed8;
        }
      }
    }
  }

  input {
    width: 100%;
    padding: 0.5rem;
    border: none;
    font-size: 0.875rem;

    &:focus {
      outline: none;
    }
  }
}

// 表单操作
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  padding: 2rem;
  background: #f9fafb;

  button {
    padding: 0.75rem 2rem;
    border: none;
    border-radius: 0.5rem;
    font-size: 0.875rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;

    &.btn-cancel {
      background: white;
      color: #6b7280;
      border: 1px solid #e5e7eb;

      &:hover {
        background: #f9fafb;
        border-color: #d1d5db;
      }
    }

    &.btn-submit {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      background: #2563eb;
      color: white;

      &:hover:not(:disabled) {
        background: #1d4ed8;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
      }

      &:disabled {
        opacity: 0.6;
        cursor: not-allowed;
        transform: none;
      }

      .spinner {
        width: 1rem;
        height: 1rem;
        border: 2px solid rgba(255, 255, 255, 0.3);
        border-top-color: white;
        border-radius: 50%;
        animation: spin 0.8s linear infinite;
      }
    }
  }
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

// 消息提示
.error-message,
.success-message {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin: 0 2rem 2rem;
  padding: 1rem;
  border-radius: 0.5rem;
  font-size: 0.875rem;
  font-weight: 500;
}

.error-message {
  background: #fef2f2;
  color: #dc2626;
  border: 1px solid #fee2e2;

  svg {
    flex-shrink: 0;
    color: #dc2626;
  }
}

.success-message {
  background: #f0fdf4;
  color: #16a34a;
  border: 1px solid #dcfce7;

  svg {
    flex-shrink: 0;
    stroke: #16a34a;
  }
}
</style>

