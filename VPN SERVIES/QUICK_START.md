# VPN Service Portal - Quick Start Guide

## ✅ Project Successfully Created!

Your complete VPN Service Website with Dashboard is ready to use!

---

## 🚀 Running the Application

### Option 1: Using the Start Script (Easiest)

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### Option 2: Manual Start

1. Install dependencies:
```bash
pip install fastapi uvicorn[standard] sqlalchemy bcrypt python-multipart jinja2 itsdangerous passlib pydantic pydantic-settings email-validator
```

2. Run the server:
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 🌐 Accessing the Application

- **Homepage**: http://localhost:8000
- **Login**: http://localhost:8000/login
- **Signup**: http://localhost:8000/signup
- **Dashboard**: http://localhost:8000/dashboard
- **Admin Panel**: http://localhost:8000/admin

---

## 🔑 Default Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important**: Change this password after first login!

---

## 📋 Features Included

### ✅ User Features
- [x] User registration and login
- [x] Secure password hashing with bcrypt
- [x] Session-based authentication
- [x] Personal dashboard with analytics
- [x] Download VPN configuration files
- [x] View session history and bandwidth usage
- [x] Interactive charts (Chart.js)

### ✅ Admin Features
- [x] User management panel
- [x] VPN configuration management
- [x] Activity logs viewer
- [x] System-wide analytics
- [x] All user sessions overview

### ✅ Development Features
- [x] Usage simulator for testing
- [x] Unit tests with pytest
- [x] Docker support
- [x] Comprehensive documentation

---

## 🗂️ Available VPN Servers

1. **US-NewYork-WG** (WireGuard)
2. **UK-London-WG** (WireGuard)
3. **DE-Berlin-WG** (WireGuard)
4. **JP-Tokyo-OpenVPN** (OpenVPN)
5. **SG-Singapore-WG** (WireGuard)

---

## 🎯 Quick Usage Guide

### 1. Create an Account
1. Go to http://localhost:8000/signup
2. Enter username, email, and password (min 6 characters)
3. Click "Sign Up"

### 2. Login
1. Go to http://localhost:8000/login
2. Enter your credentials
3. Click "Login"

### 3. Download VPN Configs
1. Navigate to Dashboard
2. Find "Available VPN Servers" section
3. Click "Download Config" for any server

### 4. Generate Test Data
1. In the Dashboard, scroll to "Usage Simulator"
2. Click "Generate Fake Sessions"
3. Refresh to see updated charts and stats

### 5. Access Admin Panel (Admin Only)
1. Login with admin credentials
2. Go to http://localhost:8000/admin
3. View all users, configs, logs, and sessions

---

## 🧪 Running Tests

```bash
pytest app/tests/ -v
```

Run with coverage:
```bash
pytest app/tests/ --cov=app
```

---

## 🐳 Docker Deployment

### Build and Run
```bash
docker-compose up -d
```

### Stop
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f
```

---

## 📁 Project Structure

```
VPN SERVIES/
├── app/
│   ├── api/routes.py          # All API endpoints
│   ├── configs/               # VPN config files
│   ├── scripts/               # Usage simulator
│   ├── static/css/            # Styling
│   ├── templates/             # HTML pages
│   ├── tests/                 # Unit tests
│   ├── utils/                 # Utilities
│   ├── database.py            # DB setup
│   ├── main.py                # FastAPI app
│   ├── models.py              # Database models
│   ├── schemas.py             # Pydantic schemas
│   └── security.py            # Auth utilities
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── start.bat                  # Windows startup
├── start.sh                   # Linux/Mac startup
└── README.md
```

---

## 🔧 Configuration

### Database
- Default: SQLite (`vpn_service.db`)
- Change via environment variable: `DATABASE_URL`

### Server Port
- Default: 8000
- Change in uvicorn command: `--port 8080`

---

## 🛠️ Troubleshooting

### Port Already in Use
```bash
# Use different port
python -m uvicorn app.main:app --port 8080
```

### Database Locked
- Close all connections to the database
- Or delete `vpn_service.db` to recreate fresh

### Module Not Found
```bash
pip install -r requirements.txt
```

---

## 📊 Dashboard Features

**Statistics Cards:**
- Total Sessions
- Data Sent (MB)
- Data Received (MB)
- Available Servers

**Charts:**
- Server Distribution (Pie Chart)
- Bandwidth Usage Over Time (Line Chart)

**Tables:**
- Recent Sessions with details
- Server info with download links

---

## 🔐 Security Features

- ✅ Bcrypt password hashing
- ✅ Session-based authentication
- ✅ HTTP-only cookies
- ✅ Input validation with Pydantic
- ✅ SQL injection protection (SQLAlchemy ORM)
- ✅ Role-based access control (user/admin)

---

## 📝 API Endpoints

### Public Routes
- `GET /` - Landing page
- `GET /signup` - Registration page
- `POST /signup` - Create account
- `GET /login` - Login page
- `POST /login` - Authenticate
- `GET /logout` - Logout

### Protected Routes
- `GET /dashboard` - User dashboard
- `GET /download/{config_id}` - Download VPN config
- `POST /simulate` - Generate test sessions

### Admin Routes
- `GET /admin` - Admin panel

---

## 🎨 Technologies Used

- **Backend**: FastAPI 
- **Database**: SQLite + SQLAlchemy
- **Frontend**: Bootstrap 5 + Jinja2
- **Charts**: Chart.js
- **Auth**: bcrypt
- **Testing**: pytest
- **Container**: Docker

---

## 📞 Support

For issues or questions:
1. Check the main README.md
2. Review error logs in terminal
3. Check browser console for frontend issues

---

## 🎉 Success!

Your VPN Service Portal is fully operational and ready for use!

**Next Steps:**
1. Create a test account
2. Generate some fake sessions
3. Explore the dashboard
4. Try downloading a VPN config
5. Access admin panel with default credentials

**Enjoy your VPN Service Portal!** 🚀
