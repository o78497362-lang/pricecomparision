#!/usr/bin/env python3
"""
Complete SR Store Setup Script
This script sets up everything needed for the SR Store application.
"""

import os
import sys
import subprocess
from app import app, db, User

def check_dependencies():
    """Check if all required packages are installed"""
    required_packages = ['flask', 'flask-sqlalchemy', 'flask-cors', 'werkzeug']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Installing missing packages...")
        
        for package in missing_packages:
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
                print(f"✅ Installed {package}")
            except subprocess.CalledProcessError:
                print(f"❌ Failed to install {package}")
                return False
    
    print("✅ All dependencies are installed")
    return True

def setup_database():
    """Create database tables and add sample users"""
    with app.app_context():
        try:
            # Drop existing tables and create new ones
            db.drop_all()
            db.create_all()
            print("✅ Database tables created successfully!")
            
            # Check if users already exist
            if User.query.first():
                print("ℹ️  Sample users already exist")
                return True
            
            # Create sample users with enhanced data
            users_data = [
                {
                    'username': 'admin',
                    'email': 'admin@srstore.com',
                    'password': 'admin123',
                    'first_name': 'Admin',
                    'last_name': 'User',
                    'phone': '+1-555-0001',
                    'role': 'admin'
                },
                {
                    'username': 'manager',
                    'email': 'manager@srstore.com',
                    'password': 'manager123',
                    'first_name': 'Store',
                    'last_name': 'Manager',
                    'phone': '+1-555-0002',
                    'role': 'manager'
                },
                {
                    'username': 'john_doe',
                    'email': 'john.doe@example.com',
                    'password': 'password123',
                    'first_name': 'John',
                    'last_name': 'Doe',
                    'phone': '+1-555-0123',
                    'role': 'customer'
                },
                {
                    'username': 'jane_smith',
                    'email': 'jane.smith@example.com',
                    'password': 'password456',
                    'first_name': 'Jane',
                    'last_name': 'Smith',
                    'phone': '+1-555-0456',
                    'role': 'customer'
                },
                {
                    'username': 'test',
                    'email': 'test@example.com',
                    'password': 'test123',
                    'first_name': 'Test',
                    'last_name': 'User',
                    'phone': '+1-555-9999',
                    'role': 'customer'
                },
                {
                    'username': 'demo',
                    'email': 'demo@srstore.com',
                    'password': 'demo123',
                    'first_name': 'Demo',
                    'last_name': 'Account',
                    'role': 'customer'
                }
            ]
            
            print("👥 Adding sample users...")
            for user_data in users_data:
                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                    phone=user_data.get('phone'),
                    role=user_data.get('role', 'customer')
                )
                user.set_password(user_data['password'])
                db.session.add(user)
            
            db.session.commit()
            print(f"✅ Added {len(users_data)} sample users successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Database setup failed: {str(e)}")
            return False

def create_batch_files():
    """Create convenient batch files for Windows"""
    
    # Server start batch file
    server_bat = """@echo off
title SR Store Server
echo ========================================
echo           SR Store Server
echo ========================================
echo.
echo Starting Flask server...
echo Server will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.
python app.py
pause"""
    
    with open('start_server.bat', 'w') as f:
        f.write(server_bat)
    
    # Database setup batch file
    db_bat = """@echo off
title SR Store Database Setup
echo ========================================
echo        SR Store Database Setup
echo ========================================
echo.
python complete_setup.py
pause"""
    
    with open('setup_database.bat', 'w') as f:
        f.write(db_bat)
    
    # Complete setup batch file
    setup_bat = """@echo off
title SR Store Complete Setup
echo ========================================
echo       SR Store Complete Setup
echo ========================================
echo.
echo This will set up the complete SR Store application
echo.
pause
python complete_setup.py
echo.
echo Setup complete! You can now start the server.
echo.
pause"""
    
    with open('complete_setup.bat', 'w') as f:
        f.write(setup_bat)
    
    print("✅ Created batch files for easy setup")

def display_credentials():
    """Display available login credentials"""
    print("\n" + "="*60)
    print("🔐 AVAILABLE LOGIN CREDENTIALS")
    print("="*60)
    
    credentials = [
        ("Admin Account", "admin", "admin123", "Full system access"),
        ("Manager Account", "manager", "manager123", "Store management"),
        ("Test Account", "test", "test123", "Quick testing"),
        ("Demo Account", "demo", "demo123", "Demonstration"),
        ("John Doe", "john_doe", "password123", "Sample customer"),
        ("Jane Smith", "jane_smith", "password456", "Sample customer")
    ]
    
    for name, username, password, description in credentials:
        print(f"\n📋 {name}")
        print(f"   Username: {username}")
        print(f"   Password: {password}")
        print(f"   Role:     {description}")
    
    print("\n" + "="*60)
    print("💡 You can use either USERNAME or EMAIL to login")
    print("="*60)

def display_instructions():
    """Display setup completion instructions"""
    print("\n" + "🎉" + " "*20 + "SETUP COMPLETE!" + " "*20 + "🎉")
    print("\n📋 NEXT STEPS:")
    print("="*60)
    print("🚀 EASIEST WAY TO START:")
    print("   Double-click 'start_complete.bat' - This starts everything!")
    print()
    print("🌐 MANUAL START:")
    print("1. Start API Server:")
    print("   • Double-click 'start_server.bat'")
    print("   • OR run: python app.py")
    print()
    print("2. Start Website Server:")
    print("   • Double-click 'start_website.bat'")
    print("   • OR run: python serve_files.py")
    print()
    print("3. Open your browser to: http://localhost:8000 (products catalog loads automatically)")
    print()
    print("🔑 LOGIN:")
    print("   Use any credentials shown above")
    print("   You'll see your profile page after login!")
    print()
    print("🔧 TROUBLESHOOTING:")
    print("• Use the file server (port 8000) to avoid CORS errors")
    print("• Make sure both servers are running")
    print("• Check README.md for detailed help")
    print()
    print("📁 KEY FILES:")
    print("• start_complete.bat - Start everything (RECOMMENDED)")
    print("• index.html - Welcome page")
    print("• login.html - Login/Register page") 
    print("• products.html - Products catalog page")
    print("• admin_dashboard.html - Admin dashboard")
    print("• README.md - Complete documentation")
    print("• users.db - Your database")
    print()
    print("🎯 QUICK TEST:")
    print("1. Double-click 'start_complete.bat'")
    print("2. Browser opens automatically to products catalog")
    print("3. Browse products immediately (no login required)")
    print("4. Click 'Login' in top-right to access account features")
    print("5. Use admin/admin123 for admin dashboard access")

def main():
    """Main setup function"""
    print("🚀 SR Store Complete Setup")
    print("="*50)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Setup failed due to missing dependencies")
        return False
    
    # Setup database
    if not setup_database():
        print("❌ Setup failed during database creation")
        return False
    
    # Create batch files
    create_batch_files()
    
    # Display credentials
    display_credentials()
    
    # Display instructions
    display_instructions()
    
    return True

if __name__ == '__main__':
    success = main()
    if not success:
        print("\n❌ Setup failed. Please check the errors above.")
        input("Press Enter to exit...")
    else:
        print("\n✅ Setup completed successfully!")
        input("Press Enter to exit...")