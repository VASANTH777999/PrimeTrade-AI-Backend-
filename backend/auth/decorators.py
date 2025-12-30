from functools import wraps
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request
from backend.models import User, db
from backend.utils.errors import ForbiddenError, UnauthorizedError

def admin_required():
    """Decorator to require admin role"""
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()
            current_user_id = get_jwt_identity()
            
            user = db.session.get(User, current_user_id)
            if not user:
                raise UnauthorizedError('User not found')
            
            if user.role != 'admin':
                raise ForbiddenError('Admin access required')
            
            return fn(*args, **kwargs)
        return decorator
    return wrapper

def get_current_user():
    """Get current authenticated user"""
    verify_jwt_in_request()
    current_user_id = get_jwt_identity()
    
    user = db.session.get(User, current_user_id)
    if not user:
        raise UnauthorizedError('User not found')
    
    return user
