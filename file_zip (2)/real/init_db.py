#!/usr/bin/env python3
"""
Database Initialization Script
This script creates the database tables and optionally adds sample data.
"""

from app import app, db, User

def create_tables():
    """Create all database tables"""
    with app.app_context():
        # Drop all tables (use with caution in production!)
        db.drop_all()
        print("Dropped existing tables...")
        
        # Create all tables
        db.create_all()
        print("Created all tables successfully!")

def add_sample_data():
    """Add some sample users for testing"""
    with app.app_context():
        # Check if any users already exist
        if User.query.first():
            print("Sample data already exists, skipping...")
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
            }
        ]
        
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
        print(f"Added {len(users_data)} sample users successfully!")
        
        # Display the created users
        users = User.query.all()
        print("\nCreated users:")
        for user in users:
            print(f"- {user.username} ({user.email}) - {user.first_name} {user.last_name}")

if __name__ == '__main__':
    print("Initializing database...")
    
    # Create tables
    create_tables()
    
    # Ask if user wants sample data
    while True:
        choice = input("\nDo you want to add sample data? (y/n): ").lower().strip()
        if choice in ['y', 'yes']:
            add_sample_data()
            break
        elif choice in ['n', 'no']:
            print("Skipping sample data...")
            break
        else:
            print("Please enter 'y' or 'n'")
    
    print("\nDatabase initialization complete!")
    print("\nTo start the server, run: python app.py")
    print("API will be available at: http://localhost:5000")