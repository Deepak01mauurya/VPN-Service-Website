# VPN Service Website with Dashboard

A complete, deployable FastAPI-based VPN service portal with user authentication, dashboard analytics, and admin panel.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

✅ **User Authentication**
- Secure registration and login system
- Bcrypt password hashing
- Session-based authentication

✅ **VPN Configuration Management**
- Download WireGuard and OpenVPN configs
- Multiple server locations (US, UK, DE, JP, SG)
- Easy config file distribution

✅ **Interactive Dashboard**
- Real-time usage statistics
- Bandwidth tracking (sent/received)
- Session history and analytics
- Chart.js visualizations (pie charts, line graphs)

✅ **Admin Panel**
- User management
- Configuration management
- Activity logs
- System-wide analytics

✅ **Usage Simulator**
- Generate fake session data for testing
- Realistic bandwidth and duration simulation

## Tech Stack

- **Backend**: FastAPI + Pydantic
- **Frontend**: Jinja2 templates + Bootstrap 5 + Chart.js
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: bcrypt password hashing + session tokens
- **Testing**: pytest with test coverage
- **Containerization**: Docker + docker-compose

## Project Structure

```
VPN SERVIES/
├── app/
│   ├── api/
│   │   └── routes.py          # API endpoints and route handlers
│   ├── configs/               # VPN configuration files
│   │   ├── US-NewYork-WG.conf
│   │   ├── UK-London-WG.conf
│   │   ├── DE-Berlin-WG.conf
│   │   ├── JP-Tokyo-OpenVPN.ovpn
│   │   └── SG-Singapore-WG.conf
│   ├── scripts/
│   │   └── usage_simulator.py # Fake data generator
│   ├── static/
│   │   └── css/
│   │       └── style.css      # Custom styles
│   ├── templates/             # Jinja2 HTML templates
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── signup.html
│   │   ├── dashboard.html
│   │   └── admin.html
│   ├── tests/
│   │   └── test_auth.py       # Unit tests
│   ├── utils/
│   │   └── config_loader.py   # Config file utilities
│   ├── database.py            # Database configuration
│   ├── main.py                # FastAPI application
│   ├── models.py              # SQLAlchemy models
│   ├── schemas.py             # Pydantic schemas
│   └── security.py            # Auth utilities
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker image configuration
├── docker-compose.yml         # Docker compose setup
└── README.md                  # This file
```

## Installation & Setup

### Option 1: Local Development

#### Prerequisites
- Python 3.11 or higher
- pip package manager

#### Steps

1. **Navigate to the project directory**
   ```bash
   cd "d:\VPN SERVIES"
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   
   # On Windows CMD:
   venv\Scripts\activate.bat
   
   # On Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python -m uvicorn app.main:app --reload
   ```

5. **Access the application**
   - Open your browser and navigate to: `http://localhost:8000`
   - Admin panel: `http://localhost:8000/admin`

### Option 2: Docker Deployment

#### Prerequisites
- Docker
- Docker Compose

#### Steps

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

2. **Access the application**
   - Open your browser and navigate to: `http://localhost:8000`

3. **Stop the application**
   ```bash
   docker-compose down
   ```

## Default Credentials

The application creates a default admin account on first startup:

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change this password immediately in a production environment!

## Usage Guide

### User Registration
1. Navigate to `http://localhost:8000/signup`
2. Fill in username, email, and password (minimum 6 characters)
3. Click "Sign Up"

### User Login
1. Navigate to `http://localhost:8000/login`
2. Enter your username and password
3. Click "Login"

### Dashboard Features

**Statistics Overview**
- Total sessions count
- Total data sent/received
- Available servers count

**VPN Server Management**
- View available servers by country
- Download configuration files (.conf for WireGuard, .ovpn for OpenVPN)

**Analytics Charts**
- Server distribution pie chart
- Bandwidth usage line chart over time

**Session History**
- Recent connection sessions
- Data transfer details
- Connection duration

**Usage Simulator**
- Click "Generate Fake Sessions" to create test data
- Simulates realistic VPN usage patterns

### Admin Panel (Admin Users Only)

Access at `http://localhost:8000/admin`

**User Management**
- View all registered users
- Monitor user roles and creation dates

**Configuration Management**
- View all VPN configuration files
- Monitor server locations and types

**Activity Logs**
- Track user actions
- Monitor system events
- Download activities

**System Analytics**
- View all user sessions
- Bandwidth usage across all users

## API Endpoints

### Public Routes
- `GET /` - Landing page
- `GET /signup` - Registration page
- `POST /signup` - Create user account
- `GET /login` - Login page
- `POST /login` - Authenticate user
- `GET /logout` - Logout user

### Protected Routes (Require Authentication)
- `GET /dashboard` - User dashboard
- `GET /download/{config_id}` - Download VPN config file
- `POST /simulate` - Generate fake session data

### Admin Routes (Require Admin Role)
- `GET /admin` - Admin panel

## Database Schema

### User Table
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email address
- `password_hash`: Bcrypt hashed password
- `role`: User role (user/admin)
- `created_at`: Account creation timestamp

### VPNConfig Table
- `id`: Primary key
- `name`: Config file name
- `file_path`: Path to config file
- `country`: Server country
- `server_type`: WireGuard or OpenVPN
- `created_at`: Config creation timestamp

### Session Table
- `id`: Primary key
- `user_id`: Foreign key to User
- `server`: Server name
- `bytes_sent`: Bytes sent during session
- `bytes_recv`: Bytes received during session
- `duration_seconds`: Session duration
- `timestamp`: Session start time

### Log Table
- `id`: Primary key
- `action`: Action description
- `user_id`: Foreign key to User (optional)
- `timestamp`: Log timestamp
- `details`: Additional details

## Running Tests

```bash
# Run all tests
pytest app/tests/

# Run with coverage
pytest app/tests/ --cov=app

# Run specific test file
pytest app/tests/test_auth.py -v
```

## Configuration

### Environment Variables

You can customize the application using environment variables:

- `DATABASE_URL`: Database connection string (default: `sqlite:///./vpn_service.db`)

### Adding VPN Configs

1. Place your `.conf` (WireGuard) or `.ovpn` (OpenVPN) files in `app/configs/`
2. Restart the application
3. Configs will be automatically loaded into the database

## Development

### Project Dependencies

Core packages:
- `fastapi`: Web framework
- `uvicorn`: ASGI server
- `sqlalchemy`: ORM
- `pydantic`: Data validation
- `bcrypt`: Password hashing
- `jinja2`: Template engine
- `pytest`: Testing framework

### Code Structure

- **Models** (`models.py`): Database table definitions
- **Schemas** (`schemas.py`): Request/response validation
- **Routes** (`routes.py`): API endpoint handlers
- **Security** (`security.py`): Authentication utilities
- **Database** (`database.py`): Database connection management

## Security Features

✅ **Password Security**
- Bcrypt hashing with salt
- Minimum 6-character requirement
- Password strength validation

✅ **Session Management**
- Secure session tokens
- HTTP-only cookies
- 24-hour session expiration

✅ **Input Validation**
- Pydantic schema validation
- SQL injection prevention via SQLAlchemy ORM
- CORS middleware configuration

✅ **Access Control**
- Role-based authorization (user/admin)
- Protected routes with authentication checks

## Troubleshooting

### Common Issues

**Port Already in Use**
```bash
# Change port in startup command
uvicorn app.main:app --port 8080
```

**Database Locked Error**
- Close any other processes accessing the SQLite database
- Delete `vpn_service.db` and restart (will recreate with fresh data)

**Module Not Found Error**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

**Template Not Found**
- Verify templates are in `app/templates/` directory
- Check file paths in `routes.py`

## Deployment Considerations

### Production Checklist

- [ ] Change default admin password
- [ ] Use PostgreSQL instead of SQLite for better concurrency
- [ ] Set up HTTPS with SSL certificates
- [ ] Configure proper CORS origins
- [ ] Enable rate limiting
- [ ] Set up proper logging
- [ ] Use environment variables for secrets
- [ ] Configure backup strategy
- [ ] Set up monitoring and alerts

### Recommended Production Setup

```python
# Use PostgreSQL
DATABASE_URL = "postgresql://user:password@localhost/vpndb"

# Enable HTTPS
uvicorn.run(app, host="0.0.0.0", port=443, ssl_keyfile="key.pem", ssl_certfile="cert.pem")
```

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact the development team

## Acknowledgments

- FastAPI framework and community
- Bootstrap for responsive UI components
- Chart.js for beautiful data visualizations
- WireGuard and OpenVPN projects

---

**Built with ❤️ for secure internet access**
