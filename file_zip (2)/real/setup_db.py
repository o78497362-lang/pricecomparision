#!/usr/bin/env python3
"""
Quick Database Setup Script
This script creates the database tables and adds sample users.
"""

from app import app, db, User

def setup_database():
    """Create database tables and add sample users"""
    with app.app_context():
        print("Setting up database...")
        
        # Create all tables
        db.create_all()
        print("✓ Database tables created successfully!")
        
        # Check if users already exist
        if User.query.first():
            print("✓ Sample users already exist")
            return
        
        # Create sample users
        users_data = [
            {
                'username': 'admin',
                'email': 'admin@example.com',
                'password': 'admin123',
                'first_name': 'Admin',
                'last_name': 'User',
                'phone': '+1234567890'
            },
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'password': 'password123',
                'first_name': 'John',
                'last_name': 'Doe',
                'phone': '+1987654321'
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'password': 'password456',
                'first_name': 'Jane',
                'last_name': 'Smith'
            },
            {
                'username': 'test',
                'email': 'test@example.com',
                'password': 'test123',
                'first_name': 'Test',
                'last_name': 'User'
            }
        ]
        
        print("Adding sample users...")
        for user_data in users_data:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                phone=user_data.get('phone')
            )
            user.set_password(user_data['password'])
            db.session.add(user)
        
        db.session.commit()
        print(f"✓ Added {len(users_data)} sample users successfully!")
        
        # Display the created users
        users = User.query.all()
        print("\n📋 Available Login Credentials:")
        print("=" * 50)
        for user in users:
            print(f"Username: {user.username}")
            print(f"Email:    {user.email}")
            print(f"Password: (check users_data above)")
            print(f"Name:     {user.first_name} {user.last_name}")
            print("-" * 30)
        
        print("\n🚀 Database setup complete!")
        print("You can now start the server with: python app.py")

if __name__ == '__main__':
    setup_database()