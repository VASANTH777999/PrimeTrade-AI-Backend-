import re
from email_validator import validate_email, EmailNotValidError

def validate_email_address(email):
    """Validate email format"""
    try:
        valid = validate_email(email)
        return True, valid.email
    except EmailNotValidError as e:
        return False, str(e)

def validate_password(password):
    """
    Validate password strength
    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    
    return True, "Password is valid"

def validate_username(username):
    """
    Validate username
    Requirements:
    - 3-80 characters
    - Alphanumeric and underscores only
    """
    if not username or len(username) < 3 or len(username) > 80:
        return False, "Username must be between 3 and 80 characters"
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False, "Username can only contain letters, numbers, and underscores"
    
    return True, "Username is valid"

def validate_product_data(data):
    """Validate product data"""
    errors = []
    
    # Name validation
    if not data.get('name') or len(data['name'].strip()) < 3:
        errors.append("Product name must be at least 3 characters")
    
    # Price validation
    try:
        price = float(data.get('price', 0))
        if price <= 0:
            errors.append("Price must be greater than 0")
    except (ValueError, TypeError):
        errors.append("Invalid price format")
    
    # Category validation
    if not data.get('category') or len(data['category'].strip()) < 2:
        errors.append("Category must be at least 2 characters")
    
    # Stock validation
    try:
        stock = int(data.get('stock', 0))
        if stock < 0:
            errors.append("Stock cannot be negative")
    except (ValueError, TypeError):
        errors.append("Invalid stock format")
    
    # SKU validation
    if not data.get('sku') or len(data['sku'].strip()) < 3:
        errors.append("SKU must be at least 3 characters")
    
    return len(errors) == 0, errors

def sanitize_input(text):
    """Sanitize user input to prevent XSS"""
    if not text:
        return text
    
    # Remove potentially dangerous characters
    dangerous_chars = ['<', '>', '"', "'", '&', ';']
    sanitized = str(text)
    
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, '')
    
    return sanitized.strip()
