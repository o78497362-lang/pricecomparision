# SR Store - User Management System

A complete user management system with secure authentication, profile management, and a beautiful web interface.

## 🚀 Quick Start

### Option 1: Complete Setup (Recommended)
1. **Double-click** `complete_setup.bat` to set up everything
2. **Double-click** `start_complete.bat` to start both servers
3. **Open your browser** to http://localhost:8000 (products catalog loads automatically)

### Option 2: Manual Setup
1. Run `python complete_setup.py` to set up the database
2. Run `python app.py` to start the API server
3. Run `python serve_files.py` to start the file server
4. Open http://localhost:8000 in your browser

## 📋 Features

- **User Authentication**: Secure login and registration
- **Profile Management**: View and manage user profiles
- **Cross-Browser Compatible**: Works in all modern browsers
- **Responsive Design**: Mobile and desktop friendly
- **Real-time Data**: Live user information display
- **Secure Sessions**: Session-based authentication
- **Role-Based Access**: Admin, manager, and customer roles

## 🔐 Login Credentials

| Account Type | Username | Password | Description | Redirects To |
|-------------|----------|----------|-------------|--------------|
| Admin | `admin` | `admin123` | Full system access | Admin Dashboard |
| Manager | `manager` | `manager123` | Store management | Compare Page |
| Test | `test` | `test123` | Quick testing | Compare Page |
| Demo | `demo` | `demo123` | Demonstration | Compare Page |
| Customer | `john_doe` | `password123` | Sample customer | Compare Page |
| Customer | `jane_smith` | `password456` | Sample customer | Compare Page |

*Note: You can use either username or email to login*

## 📁 File Structure

```
sr-store/
├── index.html          # Welcome page
├── login.html          # Login/Register page
├── products.html       # Products catalog page
├── compare.html        # Product comparison page
├── admin_dashboard.html # Admin dashboard
├── app.py             # Flask API server
├── serve_files.py     # File server for HTML
├── complete_setup.py  # Complete setup script
├── start_complete.bat # Start both servers
├── start_server.bat   # Start API server only
├── start_website.bat  # Start file server only
├── users.db          # SQLite database
└── README.md         # This file
```

## 🌐 URLs

- **Website**: http://localhost:8000 (opens products catalog by default)
- **API**: http://localhost:5000
- **Products Page**: http://localhost:8000/ or http://localhost:8000/products.html (DEFAULT)
- **Login Page**: http://localhost:8000/login.html
- **Welcome Page**: http://localhost:8000/index.html
- **Admin Dashboard**: http://localhost:8000/admin_dashboard.html (admin only)
- **Compare Page**: http://localhost:8000/compare.html (product comparison)

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| POST | `/register` | Register new user |
| POST | `/login` | User login |
| POST | `/logout` | User logout |
| GET | `/me` | Get current user |
| GET | `/users` | Get all users |
| GET | `/me` | Get current user |
| GET | `/users/<id>` | Get user by ID |
| PUT | `/users/<id>` | Update user |
| DELETE | `/users/<id>` | Delete user |

## 🛠️ Requirements

- Python 3.6+
- Flask
- Flask-SQLAlchemy
- Flask-CORS
- Werkzeug

*All dependencies are automatically installed by the setup script*

## 🔍 Troubleshooting

### Server Won't Start
- Make sure Python is installed and in your PATH
- Check if ports 5000 and 8000 are available
- Run `python complete_setup.py` to reinstall dependencies

### CORS Errors
- Make sure both servers are running
- Use the file server (port 8000) instead of opening HTML files directly
- Clear browser cache and cookies

### Database Errors
- Run `python complete_setup.py` to recreate the database
- Check if `users.db` file exists and is not corrupted

### Login Issues
- Verify the API server is running on port 5000
- Check browser console for error messages
- Try using different login credentials

## 🎨 Customization

### Adding New Users
1. Register through the web interface, or
2. Add users programmatically using the API, or
3. Modify `complete_setup.py` to add more sample users

### Styling
- Edit the CSS in the HTML files to customize appearance
- All styles are embedded for easy modification

### Database Schema
- Modify the `User` model in `app.py`
- Run the setup script again to apply changes

## 🔒 Security Features

- Password hashing with Werkzeug
- Session-based authentication
- CORS protection
- Input validation
- SQL injection prevention
- XSS protection

## 📱 Browser Compatibility

✅ **Fully Supported:**
- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

✅ **Mobile Browsers:**
- Chrome Mobile
- Safari Mobile
- Firefox Mobile

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Verify all servers are running
3. Check browser console for errors
4. Ensure all dependencies are installed

---

**Made with ❤️ for SR Store**