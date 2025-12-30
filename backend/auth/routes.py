from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from backend.models import User, db
from backend.utils.validators import validate_email_address, validate_password, validate_username, sanitize_input
from backend.utils.errors import BadRequestError, UnauthorizedError, ConflictError, ValidationError
from backend.auth.decorators import get_current_user

auth_bp = Blueprint('auth', __name__, url_prefix='/api/v1/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    if not data:
        raise BadRequestError('No data provided')
    
    # Extract and sanitize inputs
    username = sanitize_input(data.get('username', ''))
    email = sanitize_input(data.get('email', ''))
    password = data.get('password', '')
    role = data.get('role', 'user')
    
    # Validate username
    valid, message = validate_username(username)
    if not valid:
        raise ValidationError(message)
    
    # Validate email
    valid, result = validate_email_address(email)
    if not valid:
        raise ValidationError(f'Invalid email: {result}')
    email = result
    
    # Validate password
    valid, message = validate_password(password)
    if not valid:
        raise ValidationError(message)
    
    # Validate role
    if role not in ['user', 'admin']:
        role = 'user'
    
    # Check if user already exists
    if User.query.filter_by(username=username).first():
        raise ConflictError('Username already exists')
    
    if User.query.filter_by(email=email).first():
        raise ConflictError('Email already exists')
    
    # Create new user
    user = User(username=username, email=email, role=role)
    user.set_password(password)
    
    try:
        db.session.add(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise BadRequestError(f'Failed to create user: {str(e)}')
    
    # Generate tokens
    access_token = create_access_token(identity=user.id)
    refresh_token = create_refresh_token(identity=user.id)
    
    return jsonify({
        'status': 'success',
        'message': 'User registered successfully',
        'user': user.to_dict(),
        'access_token': access_token,
        'refresh_token': refresh_token
    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data:
        raise BadRequestError('No data provided')
    
    email = sanitize_input(data.get('email', ''))
    password = data.get('password', '')
    
    if not email or not password:
        raise BadRequestError('Email and password are required')
    
    # Find user by email
    user = User.query.filter_by(email=email).first()
    
    if not user or not user.check_password(password):
        raise UnauthorizedError('Invalid email or password')
    
    # Generate tokens
    access_token = create_access_token(identity=user.id)
    refresh_token = create_refresh_token(identity=user.id)
    
    return jsonify({
        'status': 'success',
        'message': 'Login successful',
        'user': user.to_dict(),
        'access_token': access_token,
        'refresh_token': refresh_token
    }), 200

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    """Refresh access token"""
    current_user_id = get_jwt_identity()
    access_token = create_access_token(identity=current_user_id)
    
    return jsonify({
        'status': 'success',
        'access_token': access_token
    }), 200

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current user profile"""
    user = get_current_user()
    
    return jsonify({
        'status': 'success',
        'user': user.to_dict(include_products=True)
    }), 200

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """Update current user profile"""
    user = get_current_user()
    data = request.get_json()
    
    if not data:
        raise BadRequestError('No data provided')
    
    # Update username if provided
    if 'username' in data:
        username = sanitize_input(data['username'])
        valid, message = validate_username(username)
        if not valid:
            raise ValidationError(message)
        
        # Check if username is taken by another user
        existing = User.query.filter_by(username=username).first()
        if existing and existing.id != user.id:
            raise ConflictError('Username already exists')
        
        user.username = username
    
    # Update email if provided
    if 'email' in data:
        email = sanitize_input(data['email'])
        valid, result = validate_email_address(email)
        if not valid:
            raise ValidationError(f'Invalid email: {result}')
        
        # Check if email is taken by another user
        existing = User.query.filter_by(email=result).first()
        if existing and existing.id != user.id:
            raise ConflictError('Email already exists')
        
        user.email = result
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise BadRequestError(f'Failed to update profile: {str(e)}')
    
    return jsonify({
        'status': 'success',
        'message': 'Profile updated successfully',
        'user': user.to_dict()
    }), 200
