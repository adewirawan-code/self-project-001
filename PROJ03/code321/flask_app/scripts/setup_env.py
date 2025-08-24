#!/usr/bin/env python3
"""
Setup script for new VirtualBox environments.
Run this on each new VM to ensure consistency.
"""

import os
import sys
import subprocess

def run_command(command, description):
    """Run a shell command with error handling."""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def setup_environment():
    """Setup a new environment consistently."""
    print("🚀 Setting up new VirtualBox environment...")
    print("=" * 60)
    
    # 1. Install system dependencies
    commands = [
        ("sudo apt update && sudo apt upgrade -y", "Update system packages"),
        ("sudo apt install python3 python3-pip python3-venv -y", "Install Python"),
        ("sudo apt install mysql-server mysql-client -y", "Install MySQL"),
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return False
    
    # 2. Setup MySQL (simplified)
    print("🔧 Setting up MySQL...")
    mysql_commands = [
        "sudo mysql -e \"ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'rootpassword';\"",
        "sudo mysql -e \"FLUSH PRIVILEGES;\"",
        "sudo mysql -u root -prootpassword -e \"CREATE DATABASE IF NOT EXISTS code321;\"",
        "sudo mysql -u root -prootpassword -e \"CREATE USER IF NOT EXISTS 'ucode'@'localhost' IDENTIFIED BY 'Password.1';\"",
        "sudo mysql -u root -prootpassword -e \"GRANT ALL PRIVILEGES ON code321.* TO 'ucode'@'localhost';\"",
        "sudo mysql -u root -prootpassword -e \"FLUSH PRIVILEGES;\""
    ]
    
    for command in mysql_commands:
        run_command(command, "MySQL setup")
    
    # 3. Create .env file with consistent settings
    env_content = """# Consistent across all environments
DATABASE_URL=mysql+pymysql://ucode:Password.1@localhost/code321
SECRET_KEY=your-super-secure-consistent-secret-key-change-in-production
FLASK_RUN_HOST=0.0.0.0
FLASK_RUN_PORT=5001
DEBUG=False
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    print("✅ Created consistent .env file")
    
    # 4. Initialize database
    print("🔧 Initializing database...")
    try:
        subprocess.run([sys.executable, "scripts/initialize_database.py"], check=True)
        print("✅ Database initialized successfully!")
    except subprocess.CalledProcessError:
        print("❌ Database initialization failed")
        return False
    
    print("=" * 60)
    print("🎉 Environment setup completed successfully!")
    print("You can now run: python run.py")
    return True

if __name__ == '__main__':
    setup_environment()