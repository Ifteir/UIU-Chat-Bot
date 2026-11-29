# 🤖 UIU Smart ChatBot

A beautiful, modern chatbot application for United International University (UIU) with an elegant admin panel for managing the knowledge base.

## ✨ Features

- **Beautiful Modern UI**: WhatsApp-style chat bubbles with smooth animations
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Real-time Chat**: Interactive chat interface with typing indicators
- **Admin Panel**: Secure admin dashboard to add new Q&A pairs
- **Professional Styling**: Modern gradients, icons, and animations
- **Knowledge Base**: Comprehensive UIU information database

## 🎨 Screenshots

- **Main Chat Interface**: Beautiful chat bubbles with gradient colors
- **Admin Dashboard**: Professional admin panel with statistics
- **Login Page**: Secure login with modern styling

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Extract the files** to your desired directory
2. **Navigate to the project directory**:
   ```bash
   cd UIU_ChatBot_Package
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and go to:
   ```
   http://localhost:5000
   ```

## 🔧 Usage

### For Users
- Open `http://localhost:5000/` in your browser
- Start chatting with the UIU Bot
- Ask questions about UIU programs, campus, facilities, etc.

### For Admins
1. Go to `http://localhost:5000/admin-login`
2. **Login credentials**:
   - Username: `admin`
   - Password: `1234`
3. Add new Q&A pairs to expand the bot's knowledge

## 📁 Project Structure

```
UIU_ChatBot_Package/
├── app.py              # Main Flask application
├── chatbot.py          # ChatBot logic and Q&A matching
├── UIUDATA.txt         # Knowledge base (Q&A pairs)
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── templates/         # HTML templates
    ├── index.html     # Main chat interface
    ├── login.html     # Admin login page
    └── admin.html     # Admin dashboard
```

## 🛠 Technical Details

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Styling**: Modern CSS with gradients and animations
- **Icons**: Font Awesome
- **Responsive**: Mobile-first design

## 🎯 Key Components

### 1. Main Chat Interface (`/`)
- Beautiful chat bubbles
- Real-time messaging
- Typing indicators
- Auto-scroll functionality

### 2. Admin Login (`/admin-login`)
- Secure authentication
- Password visibility toggle
- Modern form styling

### 3. Admin Dashboard (`/admin`)
- Add new Q&A pairs
- Statistics overview
- Beautiful form validation
- Success/error notifications

## 🔒 Security

- Session-based admin authentication
- Input validation and sanitization
- Secure password handling

## 📝 Adding New Knowledge

1. Login to admin panel
2. Enter a clear, specific question
3. Provide a comprehensive answer
4. Click "Add to Knowledge Base"
5. The bot will immediately learn the new information

## 🎨 Customization

### Changing Colors
Edit the Tailwind config in the HTML templates:
```javascript
tailwind.config = {
    theme: {
        extend: {
            colors: {
                primary: '#0ea5e9',    // Change primary color
                secondary: '#0284c7',   // Change secondary color
                accent: '#06b6d4',      // Change accent color
            }
        }
    }
}
```

### Modifying Admin Credentials
In `app.py`, change:
```python
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"
```

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   # Kill existing Flask processes
   pkill -f "python app.py"
   ```

2. **Dependencies not found**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Permission errors**:
   ```bash
   # Make sure you have write permissions
   chmod +w UIUDATA.txt
   ```

## 🚀 Deployment

For production deployment, consider using:
- **Gunicorn**: `gunicorn -w 4 app:app`
- **uWSGI**: For better performance
- **Nginx**: As reverse proxy
- **Docker**: For containerization

## 📞 Support

If you encounter any issues:
1. Check the console output for error messages
2. Ensure all dependencies are installed
3. Verify Python version compatibility
4. Check file permissions

## 🎉 Enjoy Your Beautiful ChatBot!

Your UIU Smart ChatBot is ready to help students and visitors with information about United International University!

---

**Made with ❤️ for UIU Community**
