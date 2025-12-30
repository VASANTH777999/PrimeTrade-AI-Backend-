from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from backend.models import Product, User, db
from backend.utils.validators import validate_product_data, sanitize_input
from backend.utils.errors import BadRequestError, NotFoundError, ForbiddenError, ValidationError
from backend.auth.decorators import admin_required, get_current_user

products_bp = Blueprint('products', __name__, url_prefix='/api/v1/products')

@products_bp.route('', methods=['GET'])
def get_products():
    """Get all products with pagination and filtering"""
    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Filtering
    category = request.args.get('category')
    search = request.args.get('search')
    
    # Build query
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    if search:
        search_term = f'%{search}%'
        query = query.filter(
            db.or_(
                Product.name.ilike(search_term),
                Product.description.ilike(search_term)
            )
        )
    
    # Order by newest first
    query = query.order_by(Product.created_at.desc())
    
    # Paginate
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    products = [p.to_dict(include_creator=True) for p in pagination.items]
    
    return jsonify({
        'status': 'success',
        'products': products,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        }
    }), 200

@products_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get a single product by ID"""
    product = db.session.get(Product, product_id)
    
    if not product:
        raise NotFoundError('Product not found')
    
    return jsonify({
        'status': 'success',
        'product': product.to_dict(include_creator=True)
    }), 200

@products_bp.route('', methods=['POST'])
@jwt_required()
@admin_required()
def create_product():
    """Create a new product (admin only)"""
    user = get_current_user()
    data = request.get_json()
    
    if not data:
        raise BadRequestError('No data provided')
    
    # Validate product data
    valid, errors = validate_product_data(data)
    if not valid:
        raise ValidationError(', '.join(errors))
    
    # Sanitize inputs
    name = sanitize_input(data['name'])
    description = sanitize_input(data.get('description', ''))
    category = sanitize_input(data['category'])
    sku = sanitize_input(data['sku'])
    image_url = sanitize_input(data.get('image_url', ''))
    
    # Check if SKU already exists
    if Product.query.filter_by(sku=sku).first():
        raise BadRequestError('SKU already exists')
    
    # Create product
    product = Product(
        name=name,
        description=description,
        price=float(data['price']),
        category=category,
        stock=int(data.get('stock', 0)),
        sku=sku,
        image_url=image_url,
        user_id=user.id
    )
    
    try:
        db.session.add(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise BadRequestError(f'Failed to create product: {str(e)}')
    
    return jsonify({
        'status': 'success',
        'message': 'Product created successfully',
        'product': product.to_dict(include_creator=True)
    }), 201

@products_bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
@admin_required()
def update_product(product_id):
    """Update a product (admin only)"""
    product = db.session.get(Product, product_id)
    
    if not product:
        raise NotFoundError('Product not found')
    
    data = request.get_json()
    
    if not data:
        raise BadRequestError('No data provided')
    
    # Update fields if provided
    if 'name' in data:
        product.name = sanitize_input(data['name'])
    
    if 'description' in data:
        product.description = sanitize_input(data['description'])
    
    if 'price' in data:
        try:
            price = float(data['price'])
            if price <= 0:
                raise ValidationError('Price must be greater than 0')
            product.price = price
        except (ValueError, TypeError):
            raise ValidationError('Invalid price format')
    
    if 'category' in data:
        product.category = sanitize_input(data['category'])
    
    if 'stock' in data:
        try:
            stock = int(data['stock'])
            if stock < 0:
                raise ValidationError('Stock cannot be negative')
            product.stock = stock
        except (ValueError, TypeError):
            raise ValidationError('Invalid stock format')
    
    if 'sku' in data:
        sku = sanitize_input(data['sku'])
        # Check if SKU is taken by another product
        existing = Product.query.filter_by(sku=sku).first()
        if existing and existing.id != product.id:
            raise BadRequestError('SKU already exists')
        product.sku = sku
    
    if 'image_url' in data:
        product.image_url = sanitize_input(data['image_url'])
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise BadRequestError(f'Failed to update product: {str(e)}')
    
    return jsonify({
        'status': 'success',
        'message': 'Product updated successfully',
        'product': product.to_dict(include_creator=True)
    }), 200

@products_bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
@admin_required()
def delete_product(product_id):
    """Delete a product (admin only)"""
    product = db.session.get(Product, product_id)
    
    if not product:
        raise NotFoundError('Product not found')
    
    try:
        db.session.delete(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise BadRequestError(f'Failed to delete product: {str(e)}')
    
    return jsonify({
        'status': 'success',
        'message': 'Product deleted successfully'
    }), 200

@products_bp.route('/my-products', methods=['GET'])
@jwt_required()
def get_my_products():
    """Get products created by current user"""
    user = get_current_user()
    
    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Query user's products
    pagination = Product.query.filter_by(user_id=user.id).order_by(
        Product.created_at.desc()
    ).paginate(page=page, per_page=per_page, error_out=False)
    
    products = [p.to_dict() for p in pagination.items]
    
    return jsonify({
        'status': 'success',
        'products': products,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        }
    }), 200

@products_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all unique product categories"""
    categories = db.session.query(Product.category).distinct().all()
    categories_list = [cat[0] for cat in categories]
    
    return jsonify({
        'status': 'success',
        'categories': categories_list
    }), 200
