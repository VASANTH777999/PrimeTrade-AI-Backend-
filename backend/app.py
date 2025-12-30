from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from backend.config import config
from backend.models import db
from backend.utils.errors import register_error_handlers
from backend.auth.routes import auth_bp
from backend.products.routes import products_bp

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    JWTManager(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    
    # Health check endpoint
    @app.route('/')
    def index():
        return jsonify({
            'status': 'success',
            'message': 'PrimeTrade Backend API',
            'version': app.config['API_VERSION'],
            'endpoints': {
                'auth': '/api/v1/auth',
                'products': '/api/v1/products',
                'docs': '/api/docs'
            }
        }), 200
    
    @app.route('/health')
    def health():
        return jsonify({
            'status': 'healthy',
            'database': 'connected'
        }), 200
    
    # API documentation endpoint
    @app.route('/api/docs')
    def api_docs():
        return jsonify({
            'api_version': 'v1',
            'base_url': '/api/v1',
            'endpoints': {
                'authentication': {
                    'register': {
                        'method': 'POST',
                        'url': '/api/v1/auth/register',
                        'description': 'Register a new user',
                        'body': {
                            'username': 'string (required)',
                            'email': 'string (required)',
                            'password': 'string (required)',
                            'role': 'string (optional, default: user)'
                        }
                    },
                    'login': {
                        'method': 'POST',
                        'url': '/api/v1/auth/login',
                        'description': 'Login user',
                        'body': {
                            'email': 'string (required)',
                            'password': 'string (required)'
                        }
                    },
                    'refresh': {
                        'method': 'POST',
                        'url': '/api/v1/auth/refresh',
                        'description': 'Refresh access token',
                        'headers': {
                            'Authorization': 'Bearer <refresh_token>'
                        }
                    },
                    'profile': {
                        'method': 'GET',
                        'url': '/api/v1/auth/profile',
                        'description': 'Get current user profile',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        }
                    },
                    'update_profile': {
                        'method': 'PUT',
                        'url': '/api/v1/auth/profile',
                        'description': 'Update current user profile',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        },
                        'body': {
                            'username': 'string (optional)',
                            'email': 'string (optional)'
                        }
                    }
                },
                'products': {
                    'list': {
                        'method': 'GET',
                        'url': '/api/v1/products',
                        'description': 'Get all products with pagination',
                        'query_params': {
                            'page': 'integer (optional, default: 1)',
                            'per_page': 'integer (optional, default: 10)',
                            'category': 'string (optional)',
                            'search': 'string (optional)'
                        }
                    },
                    'get': {
                        'method': 'GET',
                        'url': '/api/v1/products/<id>',
                        'description': 'Get a single product by ID'
                    },
                    'create': {
                        'method': 'POST',
                        'url': '/api/v1/products',
                        'description': 'Create a new product (admin only)',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        },
                        'body': {
                            'name': 'string (required)',
                            'description': 'string (optional)',
                            'price': 'number (required)',
                            'category': 'string (required)',
                            'stock': 'integer (optional, default: 0)',
                            'sku': 'string (required)',
                            'image_url': 'string (optional)'
                        }
                    },
                    'update': {
                        'method': 'PUT',
                        'url': '/api/v1/products/<id>',
                        'description': 'Update a product (admin only)',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        },
                        'body': {
                            'name': 'string (optional)',
                            'description': 'string (optional)',
                            'price': 'number (optional)',
                            'category': 'string (optional)',
                            'stock': 'integer (optional)',
                            'sku': 'string (optional)',
                            'image_url': 'string (optional)'
                        }
                    },
                    'delete': {
                        'method': 'DELETE',
                        'url': '/api/v1/products/<id>',
                        'description': 'Delete a product (admin only)',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        }
                    },
                    'my_products': {
                        'method': 'GET',
                        'url': '/api/v1/products/my-products',
                        'description': 'Get products created by current user',
                        'headers': {
                            'Authorization': 'Bearer <access_token>'
                        },
                        'query_params': {
                            'page': 'integer (optional, default: 1)',
                            'per_page': 'integer (optional, default: 10)'
                        }
                    },
                    'categories': {
                        'method': 'GET',
                        'url': '/api/v1/products/categories',
                        'description': 'Get all unique product categories'
                    }
                }
            },
            'authentication': {
                'type': 'JWT',
                'header': 'Authorization: Bearer <token>',
                'token_expiry': {
                    'access_token': '1 hour',
                    'refresh_token': '30 days'
                }
            },
            'roles': {
                'user': 'Can view products, manage own profile',
                'admin': 'Can create, update, delete products'
            }
        }), 200
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    with app.app_context():
        db.create_all()
        print("Database tables created!")
    
    print("Starting PrimeTrade Backend API...")
    print("API Documentation: http://localhost:5000/api/docs")
    app.run(host='0.0.0.0', port=5000, debug=True)
