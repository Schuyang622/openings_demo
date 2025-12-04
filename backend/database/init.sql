-- ============================================
-- Openings 平台数据库初始化脚本
-- 用途：创建机会发布和管理系统的所有数据表
-- ============================================

-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS openings_db 
    DEFAULT CHARACTER SET utf8mb4 
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE openings_db;

-- ============================================
-- 用户表 (users)
-- 目的：存储平台用户信息，包括求职者、招聘者和管理员
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '用户唯一标识',
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名，用于显示和登录',
    email VARCHAR(100) NOT NULL UNIQUE COMMENT '用户邮箱',
    password_hash VARCHAR(255) NOT NULL COMMENT '密码哈希值',
    avatar_url VARCHAR(500) DEFAULT NULL COMMENT '用户头像URL',
    role ENUM('user', 'recruiter', 'admin') DEFAULT 'user' COMMENT '用户角色：普通用户/招聘者/管理员',
    status ENUM('active', 'inactive', 'banned') DEFAULT 'active' COMMENT '账户状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户信息表';

-- ============================================
-- 机会表 (openings)
-- 目的：存储所有招聘/招生机会的核心信息
-- 功能：支持多种类型的机会发布、审核和管理
-- ============================================
CREATE TABLE IF NOT EXISTS openings (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '机会唯一标识',
    
    -- 基本信息
    position_title VARCHAR(200) NOT NULL COMMENT '职位名称，如：AI/ML Intern',
    company_name VARCHAR(200) NOT NULL COMMENT '公司/机构名称',
    type ENUM('graduate_admission', 'internship', 'full_time', 'postdoc') NOT NULL COMMENT '机会类型',
    
    -- 位置信息
    location VARCHAR(200) NOT NULL COMMENT '工作地点，如：Tokyo, Japan',
    remote_allowed BOOLEAN DEFAULT FALSE COMMENT '是否支持远程工作',
    
    -- 详细描述
    description TEXT NOT NULL COMMENT '机会描述，详细信息（不超过2000字符）',
    requirements TEXT COMMENT '职位要求',
    
    -- 联系和申请信息
    submission_email VARCHAR(100) NOT NULL COMMENT '投递邮箱',
    apply_url VARCHAR(500) COMMENT '申请链接',
    source_platform VARCHAR(50) COMMENT '来源平台，如：LinkedIn, Indeed',
    
    -- 作者信息
    author_id BIGINT UNSIGNED NOT NULL COMMENT '发布者用户ID',
    author_company_page VARCHAR(500) COMMENT '发布者公司/个人主页',
    
    -- 标签和分类
    tags JSON COMMENT '标签数组，如：["Internship", "Series D"]',
    research_field VARCHAR(100) COMMENT '研究领域（适用于学术职位），如：NLP, CV',
    funding_stage VARCHAR(50) COMMENT '融资轮次（适用于创业公司），如：Series A, Series B',
    
    -- 审核状态
    status ENUM('pending', 'approved', 'rejected', 'expired') DEFAULT 'pending' COMMENT '审核状态',
    reject_reason VARCHAR(500) COMMENT '拒绝原因',
    reviewed_by BIGINT UNSIGNED COMMENT '审核人ID',
    reviewed_at TIMESTAMP NULL COMMENT '审核时间',
    
    -- 统计数据
    view_count INT UNSIGNED DEFAULT 0 COMMENT '浏览次数',
    click_count INT UNSIGNED DEFAULT 0 COMMENT '点击次数（Apply按钮）',
    
    -- 时间戳
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    expires_at TIMESTAMP NULL COMMENT '过期时间',
    
    -- 外键约束
    FOREIGN KEY (author_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (reviewed_by) REFERENCES users(id) ON DELETE SET NULL,
    
    -- 索引优化
    INDEX idx_type (type),
    INDEX idx_status (status),
    INDEX idx_location (location),
    INDEX idx_research_field (research_field),
    INDEX idx_created_at (created_at DESC),
    INDEX idx_author_id (author_id),
    INDEX idx_composite_type_status (type, status, created_at DESC),
    FULLTEXT INDEX idx_fulltext_search (position_title, company_name, description)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='机会信息表';

-- ============================================
-- 机会浏览记录表 (opening_views)
-- 目的：记录用户浏览机会的详细行为
-- 功能：用于数据分析和个性化推荐
-- ============================================
CREATE TABLE IF NOT EXISTS opening_views (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '记录唯一标识',
    opening_id BIGINT UNSIGNED NOT NULL COMMENT '机会ID',
    user_id BIGINT UNSIGNED COMMENT '用户ID（未登录则为NULL）',
    ip_address VARCHAR(45) COMMENT '访问者IP地址',
    user_agent VARCHAR(500) COMMENT '浏览器User-Agent',
    viewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '浏览时间',
    
    FOREIGN KEY (opening_id) REFERENCES openings(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_opening_id (opening_id),
    INDEX idx_user_id (user_id),
    INDEX idx_viewed_at (viewed_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='机会浏览记录表';

-- ============================================
-- 机会点击记录表 (opening_clicks)
-- 目的：记录用户点击Apply按钮的行为
-- 功能：用于转化率分析和效果评估
-- ============================================
CREATE TABLE IF NOT EXISTS opening_clicks (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '记录唯一标识',
    opening_id BIGINT UNSIGNED NOT NULL COMMENT '机会ID',
    user_id BIGINT UNSIGNED COMMENT '用户ID（未登录则为NULL）',
    ip_address VARCHAR(45) COMMENT '访问者IP地址',
    clicked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '点击时间',
    
    FOREIGN KEY (opening_id) REFERENCES openings(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_opening_id (opening_id),
    INDEX idx_user_id (user_id),
    INDEX idx_clicked_at (clicked_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='机会点击记录表';

-- ============================================
-- 数据统计表 (statistics)
-- 目的：存储每日汇总的统计数据
-- 功能：支持快速的数据监控和报表生成
-- ============================================
CREATE TABLE IF NOT EXISTS statistics (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '统计记录ID',
    stat_date DATE NOT NULL UNIQUE COMMENT '统计日期',
    total_openings INT UNSIGNED DEFAULT 0 COMMENT '总机会数',
    new_openings INT UNSIGNED DEFAULT 0 COMMENT '新增机会数',
    pending_openings INT UNSIGNED DEFAULT 0 COMMENT '待审核机会数',
    approved_openings INT UNSIGNED DEFAULT 0 COMMENT '已批准机会数',
    rejected_openings INT UNSIGNED DEFAULT 0 COMMENT '已拒绝机会数',
    total_views INT UNSIGNED DEFAULT 0 COMMENT '总浏览量',
    total_clicks INT UNSIGNED DEFAULT 0 COMMENT '总点击量',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    
    INDEX idx_stat_date (stat_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='每日统计数据表';

-- ============================================
-- 操作日志表 (audit_logs)
-- 目的：记录所有重要的系统操作
-- 功能：用于审计追踪和问题排查
-- ============================================
CREATE TABLE IF NOT EXISTS audit_logs (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '日志ID',
    user_id BIGINT UNSIGNED COMMENT '操作用户ID',
    action VARCHAR(50) NOT NULL COMMENT '操作类型，如：create, update, delete, approve, reject',
    resource_type VARCHAR(50) NOT NULL COMMENT '资源类型，如：opening, user',
    resource_id BIGINT UNSIGNED COMMENT '资源ID',
    details JSON COMMENT '操作详情（JSON格式）',
    ip_address VARCHAR(45) COMMENT '操作者IP',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '操作时间',
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_user_id (user_id),
    INDEX idx_resource (resource_type, resource_id),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='操作审计日志表';

-- ============================================
-- 插入初始管理员用户
-- 默认密码: admin123
-- 重要：生产环境请立即修改默认密码！
-- 如果遇到密码哈希问题，请运行：python init_admin.py
-- ============================================
-- 注意：如果用户已存在，需要先删除后重新插入
DELETE FROM users WHERE username = 'admin';

-- 使用简单的方式先创建，密码哈希通过Python脚本生成
-- INSERT INTO users (username, email, password_hash, role, avatar_url) VALUES 
-- ('admin', 'admin@openings.com', '', 'admin', NULL);

-- 默认密码为：admin123（请在生产环境中修改）
-- ⚠️ 请在首次运行后，使用 Python 脚本创建管理员：
-- cd backend && python init_admin.py

-- ============================================
-- 创建视图：最新机会概览
-- 目的：快速查询最新批准的机会
-- ============================================
CREATE OR REPLACE VIEW v_latest_openings AS
SELECT 
    o.id,
    o.position_title,
    o.company_name,
    o.type,
    o.location,
    o.description,
    o.submission_email,
    o.apply_url,
    o.source_platform,
    o.tags,
    o.research_field,
    o.view_count,
    o.click_count,
    o.created_at,
    u.username AS author_username,
    u.avatar_url AS author_avatar
FROM openings o
LEFT JOIN users u ON o.author_id = u.id
WHERE o.status = 'approved'
ORDER BY o.created_at DESC;

-- ============================================
-- 创建存储过程：更新每日统计
-- 目的：自动计算和更新每日统计数据
-- 执行步骤：
--   1. 统计当日各类机会数量
--   2. 统计当日浏览和点击量
--   3. 更新或插入统计表
-- ============================================
DELIMITER //

CREATE PROCEDURE update_daily_statistics(IN target_date DATE)
BEGIN
    DECLARE v_total INT DEFAULT 0;
    DECLARE v_new INT DEFAULT 0;
    DECLARE v_pending INT DEFAULT 0;
    DECLARE v_approved INT DEFAULT 0;
    DECLARE v_rejected INT DEFAULT 0;
    DECLARE v_views INT DEFAULT 0;
    DECLARE v_clicks INT DEFAULT 0;
    
    -- 统计总机会数
    SELECT COUNT(*) INTO v_total FROM openings WHERE DATE(created_at) <= target_date;
    
    -- 统计新增机会数
    SELECT COUNT(*) INTO v_new FROM openings WHERE DATE(created_at) = target_date;
    
    -- 统计各状态机会数
    SELECT COUNT(*) INTO v_pending FROM openings WHERE status = 'pending' AND DATE(created_at) <= target_date;
    SELECT COUNT(*) INTO v_approved FROM openings WHERE status = 'approved' AND DATE(created_at) <= target_date;
    SELECT COUNT(*) INTO v_rejected FROM openings WHERE status = 'rejected' AND DATE(created_at) <= target_date;
    
    -- 统计当日浏览量
    SELECT COUNT(*) INTO v_views FROM opening_views WHERE DATE(viewed_at) = target_date;
    
    -- 统计当日点击量
    SELECT COUNT(*) INTO v_clicks FROM opening_clicks WHERE DATE(clicked_at) = target_date;
    
    -- 插入或更新统计数据
    INSERT INTO statistics (
        stat_date, 
        total_openings, 
        new_openings, 
        pending_openings, 
        approved_openings, 
        rejected_openings,
        total_views,
        total_clicks
    ) VALUES (
        target_date, 
        v_total, 
        v_new, 
        v_pending, 
        v_approved, 
        v_rejected,
        v_views,
        v_clicks
    )
    ON DUPLICATE KEY UPDATE
        total_openings = v_total,
        new_openings = v_new,
        pending_openings = v_pending,
        approved_openings = v_approved,
        rejected_openings = v_rejected,
        total_views = v_views,
        total_clicks = v_clicks;
END //

DELIMITER ;

-- ============================================
-- 数据库初始化完成
-- ============================================

