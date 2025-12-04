# 部署指南

## 环境要求

- Python 3.9+
- MySQL 8.0+ 或 MariaDB 10.5+
- 至少 512MB RAM
- 至少 1GB 磁盘空间

## 开发环境部署

### 1. 克隆项目

```bash
cd backend
```

### 2. 创建虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，配置数据库连接等信息
```

### 5. 初始化数据库

```bash
# 登录MySQL
mysql -u root -p

# 执行初始化脚本
source database/init.sql
```

### 6. 启动服务

```bash
# 方式1：使用Python直接启动
python main.py

# 方式2：使用uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 方式3：使用启动脚本
chmod +x start.sh
./start.sh
```

### 7. 访问服务

- API文档：http://localhost:8000/docs
- 健康检查：http://localhost:8000/health

## 生产环境部署

### 方式1：使用 Systemd（推荐）

#### 1. 创建系统服务文件

```bash
sudo nano /etc/systemd/system/openings.service
```

```ini
[Unit]
Description=Openings Platform API
After=network.target mysql.service

[Service]
Type=simple
User=www-data
Group=www-data
WorkingDirectory=/var/www/openings/backend
Environment="PATH=/var/www/openings/backend/venv/bin"
ExecStart=/var/www/openings/backend/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### 2. 启动服务

```bash
sudo systemctl daemon-reload
sudo systemctl start openings
sudo systemctl enable openings
sudo systemctl status openings
```

### 方式2：使用 Docker

#### 1. 创建 Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建必要的目录
RUN mkdir -p logs uploads

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["python", "main.py"]
```

#### 2. 创建 docker-compose.yml

```yaml
version: '3.8'

services:
  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: your_password
      MYSQL_DATABASE: openings_db
    volumes:
      - mysql_data:/var/lib/mysql
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "3306:3306"

  api:
    build: .
    depends_on:
      - db
    environment:
      DATABASE_HOST: db
      DATABASE_PORT: 3306
      DATABASE_USER: root
      DATABASE_PASSWORD: your_password
      DATABASE_NAME: openings_db
    ports:
      - "8000:8000"
    volumes:
      - ./logs:/app/logs
      - ./uploads:/app/uploads

volumes:
  mysql_data:
```

#### 3. 启动容器

```bash
docker-compose up -d
```

### 方式3：使用 Nginx + Gunicorn

#### 1. 安装 Gunicorn

```bash
pip install gunicorn
```

#### 2. 启动 Gunicorn

```bash
gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --access-logfile logs/access.log \
  --error-logfile logs/error.log \
  --daemon
```

#### 3. 配置 Nginx

```nginx
server {
    listen 80;
    server_name api.yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # 文件上传大小限制
    client_max_body_size 10M;
}
```

#### 4. 启用配置并重启Nginx

```bash
sudo ln -s /etc/nginx/sites-available/openings /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 性能优化

### 1. 数据库优化

```sql
-- 添加索引
ALTER TABLE openings ADD INDEX idx_composite (type, status, created_at);

-- 定期清理过期数据
DELETE FROM opening_views WHERE viewed_at < DATE_SUB(NOW(), INTERVAL 90 DAY);
```

### 2. 应用优化

- 使用连接池：已在SQLAlchemy中配置
- 启用缓存：可使用Redis缓存统计数据
- 增加Worker数量：根据CPU核心数调整

### 3. 日志管理

```bash
# 使用 logrotate 管理日志
sudo nano /etc/logrotate.d/openings
```

```
/var/www/openings/backend/logs/*.log {
    daily
    rotate 30
    compress
    delaycompress
    notifempty
    create 0644 www-data www-data
    sharedscripts
    postrotate
        systemctl reload openings
    endscript
}
```

## 监控和维护

### 1. 健康检查

```bash
# 添加到crontab
*/5 * * * * curl -f http://localhost:8000/health || systemctl restart openings
```

### 2. 日志监控

```bash
# 查看实时日志
tail -f logs/*.log

# 查看错误日志
grep ERROR logs/*.log
```

### 3. 定时任务

```bash
# 添加到crontab
0 1 * * * cd /var/www/openings/backend && python -c "from app.crud.statistics import update_daily_statistics; from app.core.database import SessionLocal; from datetime import date; db = SessionLocal(); update_daily_statistics(db, date.today()); db.close()"
```

## 安全建议

1. **修改默认密码**：立即修改admin账户的默认密码
2. **使用强密钥**：修改.env中的SECRET_KEY
3. **启用HTTPS**：生产环境使用SSL证书
4. **限制访问**：使用防火墙限制数据库访问
5. **定期备份**：每日备份数据库
6. **更新依赖**：定期更新Python包

## 备份和恢复

### 备份

```bash
# 数据库备份
mysqldump -u root -p openings_db > backup_$(date +%Y%m%d).sql

# 文件备份
tar -czf uploads_backup_$(date +%Y%m%d).tar.gz uploads/
```

### 恢复

```bash
# 恢复数据库
mysql -u root -p openings_db < backup_20240101.sql

# 恢复文件
tar -xzf uploads_backup_20240101.tar.gz
```

## 故障排查

### 服务无法启动

1. 检查端口占用：`lsof -i :8000`
2. 查看日志：`tail -f logs/*.log`
3. 检查数据库连接：`mysql -u root -p`

### 性能问题

1. 查看数据库慢查询日志
2. 使用性能分析工具：`py-spy top -- python main.py`
3. 监控系统资源：`htop`

### 数据库连接失败

1. 检查MySQL服务状态
2. 验证.env中的数据库配置
3. 检查防火墙规则

## 联系支持

如遇问题，请查看：
- API文档：http://localhost:8000/docs
- 项目README：../README.md
- 健康检查：http://localhost:8000/health

