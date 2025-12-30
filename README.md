# 🚀 PrimeTrade Backend

A modern, scalable REST API with JWT authentication, role-based access control, and a stunning 3D animated frontend for managing trading products.

![PrimeTrade](https://img.shields.io/badge/PrimeTrade-v1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![React](https://img.shields.io/badge/React-18.2-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### Backend
- ✅ **JWT Authentication** - Secure token-based authentication
- ✅ **Role-Based Access Control** - User and Admin roles
- ✅ **RESTful API** - Clean, versioned API design (v1)
- ✅ **CRUD Operations** - Complete product management
- ✅ **Input Validation** - Comprehensive data validation
- ✅ **Error Handling** - Consistent error responses
- ✅ **Password Hashing** - bcrypt encryption
- ✅ **API Documentation** - Built-in API docs endpoint
- ✅ **Database ORM** - SQLAlchemy with SQLite/PostgreSQL support
- ✅ **CORS Support** - Cross-origin resource sharing

### Frontend
- ✅ **Modern UI** - Beautiful glassmorphism design
- ✅ **3D Animations** - Three.js animated background
- ✅ **Responsive Design** - Mobile-friendly interface
- ✅ **Dark Theme** - Eye-friendly dark mode
- ✅ **Real-time Updates** - Instant UI feedback
- ✅ **Protected Routes** - Secure navigation
- ✅ **Token Management** - Automatic token refresh

## 🎯 Quick Start

### Prerequisites
- Python 3.7 or higher
- Node.js 14 or higher
- npm or yarn

### Installation & Launch

**Run the entire application with a single command:**

```bash
python PrimeTrade_Backend.py
```

That's it! The script will:
1. ✅ Check Python and Node.js versions
2. ✅ Install all Python dependencies
3. ✅ Install all Node.js dependencies
4. ✅ Initialize the database with sample data
5. ✅ Start the Flask backend server (port 5000)
6. ✅ Start the React frontend server (port 3000)
7. ✅ Open your browser to http://localhost:3000

## 🔐 Default Accounts

### Admin Account
- **Email:** admin@primetrade.com
- **Password:** Admin@123
- **Permissions:** Full CRUD access to products

### User Account
- **Email:** user@primetrade.com
- **Password:** User@123
- **Permissions:** View products, manage profile

## 📡 API Endpoints

### Base URL
```
http://localhost:5000/api/v1
```

### Authentication

#### Register User
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "SecurePass123",
  "role": "user"
}
```

#### Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "SecurePass123"
}
```

#### Get Profile
```http
GET /api/v1/auth/profile
Authorization: Bearer <access_token>
```

### Products

#### List Products
```http
GET /api/v1/products?page=1&per_page=10&category=Tools&search=bitcoin
```

#### Get Single Product
```http
GET /api/v1/products/1
```

#### Create Product (Admin Only)
```http
POST /api/v1/products
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Trading Bot",
  "description": "Advanced trading bot",
  "price": 299.99,
  "category": "Tools",
  "stock": 50,
  "sku": "BOT-001",
  "image_url": "https://example.com/image.jpg"
}
```

#### Update Product (Admin Only)
```http
PUT /api/v1/products/1
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "price": 249.99,
  "stock": 75
}
```

#### Delete Product (Admin Only)
```http
DELETE /api/v1/products/1
Authorization: Bearer <access_token>
```

## 📚 API Documentation

Access the complete API documentation at:
```
http://localhost:5000/api/docs
```

## 🏗️ Project Structure

```
primetrade_backend/
├── backend/
│   ├── app.py                 # Flask application factory
│   ├── config.py              # Configuration settings
│   ├── models.py              # Database models
│   ├── auth/
│   │   ├── routes.py          # Authentication endpoints
│   │   └── decorators.py      # Role-based decorators
│   ├── products/
│   │   └── routes.py          # Product CRUD endpoints
│   └── utils/
│       ├── validators.py      # Input validation
│       └── errors.py          # Error handlers
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Background3D.js    # 3D animated background
│   │   │   └── PrivateRoute.js    # Protected route wrapper
│   │   ├── pages/
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Dashboard.js
│   │   │   └── Products.js
│   │   ├── services/
│   │   │   ├── api.js             # Axios instance
│   │   │   ├── auth.js            # Auth service
│   │   │   └── products.js        # Product service
│   │   ├── styles/
│   │   │   └── global.css
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── PrimeTrade_Backend.py      # Single-command launcher
├── requirements.txt           # Python dependencies
└── README.md
```

## 🔒 Security Features

- **Password Hashing:** bcrypt with salt
- **JWT Tokens:** Secure token-based authentication
- **Token Expiry:** Access tokens expire in 1 hour
- **Refresh Tokens:** 30-day validity
- **Input Sanitization:** XSS prevention
- **Validation:** Comprehensive input validation
- **CORS:** Configured for security
- **Role-Based Access:** Admin-only endpoints

## 🎨 Design Features

- **Glassmorphism:** Modern glass-effect cards
- **3D Animations:** Three.js particle system and floating spheres
- **Dark Theme:** Eye-friendly color palette
- **Vibrant Colors:** Purple, pink, and teal accents
- **Smooth Transitions:** CSS animations
- **Responsive:** Mobile-first design
- **Custom Scrollbar:** Styled scrollbars

## 🔧 Technology Stack

### Backend
- **Framework:** Flask 3.0
- **Database:** SQLAlchemy (SQLite/PostgreSQL)
- **Authentication:** Flask-JWT-Extended
- **Validation:** email-validator
- **CORS:** Flask-CORS
- **Password:** bcrypt

### Frontend
- **Framework:** React 18.2
- **Routing:** React Router 6
- **HTTP Client:** Axios
- **3D Graphics:** Three.js, React Three Fiber
- **Styling:** CSS3 with custom properties

## 📈 Scalability Considerations

See [SCALABILITY.md](SCALABILITY.md) for detailed scalability strategies including:
- Microservices architecture
- Caching with Redis
- Load balancing
- Database optimization
- Horizontal scaling
- Docker deployment

## 🧪 Testing

### Backend Testing
```bash
# Run backend tests
python -m pytest backend/tests/
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 🚀 Deployment

### Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up -d
```

### Manual Deployment

#### Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export FLASK_ENV=production
export DATABASE_URL=postgresql://user:pass@host/db

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:create_app()
```

#### Frontend
```bash
cd frontend

# Build for production
npm run build

# Serve with nginx or any static server
```

## 📝 Environment Variables

Create a `.env` file in the root directory:

```env
# Flask
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
FLASK_ENV=development

# Database
DATABASE_URL=sqlite:///primetrade.db
# Or for PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/primetrade

# GROQ API (Optional)
GROQ_API_KEY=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
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Built with ❤️ for modern trading platforms

## 🙏 Acknowledgments

- Flask team for the amazing framework
- React team for the powerful UI library
- Three.js for stunning 3D graphics
- All open-source contributors

---

**Happy Trading! 🚀📈**
