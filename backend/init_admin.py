"""
创建管理员用户的初始化脚本
目的：手动创建管理员账户并生成正确的密码哈希
使用方法：
  python init_admin.py              # 交互模式
  python init_admin.py --force      # 强制重置（非交互）
  python init_admin.py --check      # 仅检查是否存在
"""
import sys
import argparse
sys.path.insert(0, '.')

from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models import User, UserRole, UserStatus

def check_bcrypt():
    """
    检查 bcrypt 版本兼容性
    """
    try:
        import bcrypt
        version = bcrypt.__version__
        print(f"✅ bcrypt 版本: {version}")
        
        # 检查版本兼容性
        major_version = int(version.split('.')[0])
        if major_version >= 4:
            minor_version = int(version.split('.')[1])
            if minor_version >= 1:
                print("⚠️  警告: bcrypt 4.1.0+ 可能与 passlib 1.7.4 不兼容")
                print("   推荐版本: bcrypt==4.0.1")
                print("   修复命令: pip install bcrypt==4.0.1")
                return False
        return True
    except Exception as e:
        print(f"❌ 检查 bcrypt 失败: {e}")
        return False

def test_password_hash():
    """
    测试密码哈希功能是否正常
    """
    try:
        print("\n🧪 测试密码哈希功能...")
        test_password = "test123"
        test_hash = get_password_hash(test_password)
        print(f"✅ 密码哈希生成成功")
        print(f"   长度: {len(test_hash)} 字符")
        print(f"   格式: {test_hash[:7]}...")
        return True
    except Exception as e:
        print(f"❌ 密码哈希测试失败: {e}")
        print("\n💡 可能的解决方案:")
        print("   1. pip uninstall bcrypt -y")
        print("   2. pip install bcrypt==4.0.1")
        print("   3. 重新运行此脚本")
        return False

def create_admin(force=False):
    """
    创建管理员账户
    
    参数说明：
      force: 是否强制重置（不询问）
    """
    db = SessionLocal()
    
    try:
        print("=" * 60)
        print("🔧 Openings Platform - 管理员账户初始化")
        print("=" * 60)
        print()
        
        # 检查 bcrypt 版本
        if not check_bcrypt():
            print("\n⚠️  建议先修复 bcrypt 版本问题")
            if not force:
                cont = input("是否继续尝试? (y/n): ")
                if cont.lower() != 'y':
                    print("❌ 已取消")
                    return False
        
        # 测试密码哈希
        if not test_password_hash():
            print("\n❌ 密码哈希功能异常，无法继续")
            return False
        
        print()
        
        # 检查是否已存在admin用户
        existing_admin = db.query(User).filter(User.username == 'admin').first()
        
        if existing_admin:
            print("📋 管理员账户已存在")
            print(f"   用户名: {existing_admin.username}")
            print(f"   邮箱: {existing_admin.email}")
            print(f"   角色: {existing_admin.role}")
            print(f"   状态: {existing_admin.status}")
            print()
            
            # 询问是否重置密码
            if force:
                reset = True
                print("🔄 强制模式：重置密码...")
            else:
                reset_input = input("是否重置密码为 'admin123'? (y/n): ")
                reset = reset_input.lower() == 'y'
            
            if reset:
                try:
                    existing_admin.password_hash = get_password_hash('admin123')
                    existing_admin.status = UserStatus.active
                    db.commit()
                    print("✅ 密码已重置为: admin123")
                    print("✅ 状态已设置为: active")
                    return True
                except Exception as e:
                    print(f"❌ 密码重置失败: {e}")
                    db.rollback()
                    return False
            else:
                print("❌ 取消操作")
                return False
        
        # 创建新的管理员用户
        print("📝 创建新的管理员账户...")
        print()
        
        # 生成密码哈希
        password = 'admin123'
        password_hash = get_password_hash(password)
        
        print("📊 账户信息:")
        print(f"   用户名: admin")
        print(f"   邮箱: admin@openings.com")
        print(f"   密码: {password}")
        print(f"   密码哈希: {password_hash[:30]}...")
        print()
        
        # 创建管理员用户
        admin_user = User(
            username='admin',
            email='admin@openings.com',
            password_hash=password_hash,
            role=UserRole.admin,
            status=UserStatus.active
        )
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print("=" * 60)
        print("✅ 管理员账户创建成功！")
        print("=" * 60)
        print()
        print(f"📋 账户详情:")
        print(f"   ID: {admin_user.id}")
        print(f"   用户名: {admin_user.username}")
        print(f"   邮箱: {admin_user.email}")
        print(f"   角色: {admin_user.role}")
        print(f"   状态: {admin_user.status}")
        print()
        print("🔐 登录信息:")
        print("   用户名: admin")
        print("   密码: admin123")
        print()
        print("⚠️  生产环境请立即修改默认密码！")
        print()
        
        return True
        
    except Exception as e:
        print()
        print(f"❌ 创建失败: {e}")
        print()
        print("💡 故障排查:")
        print("   1. 检查 MySQL 服务是否运行")
        print("   2. 检查 .env 文件中的数据库配置")
        print("   3. 确认数据库 'openings_db' 已创建")
        print("   4. 确认 users 表已创建")
        print("   5. 检查 bcrypt 版本: pip list | grep bcrypt")
        print()
        db.rollback()
        return False
    finally:
        db.close()

def check_admin():
    """
    检查管理员账户是否存在
    """
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.username == 'admin').first()
        if admin:
            print("✅ 管理员账户存在")
            print(f"   用户名: {admin.username}")
            print(f"   邮箱: {admin.email}")
            print(f"   角色: {admin.role}")
            print(f"   状态: {admin.status}")
            return True
        else:
            print("❌ 管理员账户不存在")
            print("💡 运行以下命令创建: python init_admin.py")
            return False
    except Exception as e:
        print(f"❌ 检查失败: {e}")
        return False
    finally:
        db.close()

def main():
    """
    主函数
    """
    parser = argparse.ArgumentParser(
        description='Openings Platform - 管理员账户初始化工具'
    )
    parser.add_argument(
        '--force', 
        action='store_true',
        help='强制重置密码（非交互模式）'
    )
    parser.add_argument(
        '--check', 
        action='store_true',
        help='仅检查管理员账户是否存在'
    )
    
    args = parser.parse_args()
    
    if args.check:
        success = check_admin()
    else:
        success = create_admin(force=args.force)
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
