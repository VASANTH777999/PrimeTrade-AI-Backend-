#!/usr/bin/env python3
"""
PrimeTrade Backend - Single Command Launcher
Starts both backend and frontend servers with automatic dependency installation
"""

import os
import sys
import subprocess
import time
import webbrowser
import threading
from pathlib import Path

# ANSI color codes for beautiful terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    """Print beautiful ASCII banner"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
===============================================================
                                                           
              PRIMETRADE BACKEND                     
                                                           
          Modern Trading Platform with JWT Auth           
                                                           
===============================================================
{Colors.ENDC}
    """
    print(banner)

def print_step(step_num, message):
    """Print step with formatting"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}[Step {step_num}]{Colors.ENDC} {Colors.CYAN}{message}{Colors.ENDC}")

def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}[OK] {message}{Colors.ENDC}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}[ERROR] {message}{Colors.ENDC}")

def print_info(message):
    """Print info message"""
    print(f"{Colors.YELLOW}[INFO] {message}{Colors.ENDC}")

def check_python_version():
    """Check if Python version is compatible"""
    print_step(1, "Checking Python version...")
    if sys.version_info < (3, 7):
        print_error("Python 3.7 or higher is required!")
        sys.exit(1)
    print_success(f"Python {sys.version.split()[0]} detected")

def check_node_installed():
    """Check if Node.js is installed"""
    print_step(2, "Checking Node.js installation...")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True, shell=True)
        if result.returncode == 0:
            print_success(f"Node.js {result.stdout.strip()} detected")
            return True
    except:
        pass
    
    print_error("Node.js is not installed!")
    print_info("Please install Node.js from https://nodejs.org/")
    return False

def install_python_dependencies():
    """Install Python dependencies"""
    print_step(3, "Installing Python dependencies...")
    
    requirements_file = Path(__file__).parent / 'requirements.txt'
    
    if not requirements_file.exists():
        print_error("requirements.txt not found!")
        return False
    
    try:
        subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', str(requirements_file), '--quiet'],
            check=True
        )
        print_success("Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install Python dependencies: {e}")
        return False

def install_node_dependencies():
    """Install Node.js dependencies"""
    print_step(4, "Installing Node.js dependencies...")
    
    frontend_dir = Path(__file__).parent / 'frontend'
    
    if not frontend_dir.exists():
        print_error("Frontend directory not found!")
        return False
    
    try:
        # Check if node_modules exists
        node_modules = frontend_dir / 'node_modules'
        if node_modules.exists():
            print_info("Node modules already installed, skipping...")
            return True
        
        print_info("This may take a few minutes...")
        subprocess.run(
            ['npm', 'install'],
            cwd=str(frontend_dir),
            check=True,
            shell=True
        )
        print_success("Node.js dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install Node.js dependencies: {e}")
        return False

def initialize_database():
    """Initialize the database with sample data"""
    print_step(5, "Initializing database...")
    
    try:
        from backend.app import create_app
        from backend.models import db, User, Product
        
        app = create_app()
        
        with app.app_context():
            # Create all tables
            db.create_all()
            
            # Check if admin user exists
            admin = User.query.filter_by(email='admin@primetrade.com').first()
            
            if not admin:
                # Create admin user
                admin = User(
                    username='admin',
                    email='admin@primetrade.com',
                    role='admin'
                )
                admin.set_password('Admin@123')
                db.session.add(admin)
                
                # Create regular user
                user = User(
                    username='user',
                    email='user@primetrade.com',
                    role='user'
                )
                user.set_password('User@123')
                db.session.add(user)
                
                # Create sample products
                products = [
                    Product(
                        name='Bitcoin Trading Bot',
                        description='Advanced AI-powered trading bot for Bitcoin',
                        price=299.99,
                        category='Trading Bots',
                        stock=50,
                        sku='BTC-BOT-001',
                        image_url='https://images.unsplash.com/photo-1518546305927-5a555bb7020d?w=400',
                        user_id=1
                    ),
                    Product(
                        name='Forex Strategy Guide',
                        description='Comprehensive guide to forex trading strategies',
                        price=49.99,
                        category='Education',
                        stock=100,
                        sku='FOREX-GUIDE-001',
                        image_url='https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=400',
                        user_id=1
                    ),
                    Product(
                        name='Stock Market Analyzer',
                        description='Real-time stock market analysis tool',
                        price=199.99,
                        category='Tools',
                        stock=75,
                        sku='STOCK-ANALYZER-001',
                        image_url='https://images.unsplash.com/photo-1590283603385-17ffb3a7f29f?w=400',
                        user_id=1
                    ),
                    Product(
                        name='Crypto Portfolio Tracker',
                        description='Track and manage your cryptocurrency portfolio',
                        price=29.99,
                        category='Tools',
                        stock=200,
                        sku='CRYPTO-TRACKER-001',
                        image_url='https://images.unsplash.com/photo-1621761191319-c6fb62004040?w=400',
                        user_id=1
                    ),
                ]
                
                for product in products:
                    db.session.add(product)
                
                db.session.commit()
                
                print_success("Database initialized with sample data")
                print_info("Admin credentials: admin@primetrade.com / Admin@123")
                print_info("User credentials: user@primetrade.com / User@123")
            else:
                print_info("Database already initialized")
        
        return True
    except Exception as e:
        print_error(f"Failed to initialize database: {e}")
        return False

def start_backend():
    """Start Flask backend server"""
    print_step(6, "Starting Flask backend server...")
    
    try:
        from backend.app import create_app
        
        app = create_app()
        
        def run_backend():
            app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
        
        backend_thread = threading.Thread(target=run_backend, daemon=True)
        backend_thread.start()
        
        # Wait for backend to start
        time.sleep(3)
        print_success("Backend server started on http://localhost:5000")
        return True
    except Exception as e:
        print_error(f"Failed to start backend server: {e}")
        return False

def start_frontend():
    """Start React frontend server"""
    print_step(7, "Starting React frontend server...")
    
    frontend_dir = Path(__file__).parent / 'frontend'
    
    try:
        print_info("This may take a moment...")
        
        # Set environment variable to avoid browser auto-open
        env = os.environ.copy()
        env['BROWSER'] = 'none'
        
        process = subprocess.Popen(
            ['npm', 'start'],
            cwd=str(frontend_dir),
            env=env,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait for frontend to start
        time.sleep(10)
        print_success("Frontend server started on http://localhost:3000")
        return process
    except Exception as e:
        print_error(f"Failed to start frontend server: {e}")
        return None

def open_browser():
    """Open browser to the application"""
    print_step(8, "Opening browser...")
    time.sleep(2)
    
    try:
        webbrowser.open('http://localhost:3000')
        print_success("Browser opened successfully")
    except Exception as e:
        print_info("Please manually open http://localhost:3000 in your browser")

def print_final_info():
    """Print final information"""
    print(f"\n{Colors.BOLD}{Colors.GREEN}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.GREEN}*** PrimeTrade Backend is now running! ***{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.GREEN}{'='*60}{Colors.ENDC}\n")
    
    print(f"{Colors.CYAN}Frontend:{Colors.ENDC} {Colors.BOLD}http://localhost:3000{Colors.ENDC}")
    print(f"{Colors.CYAN}Backend API:{Colors.ENDC} {Colors.BOLD}http://localhost:5000{Colors.ENDC}")
    print(f"{Colors.CYAN}API Docs:{Colors.ENDC} {Colors.BOLD}http://localhost:5000/api/docs{Colors.ENDC}\n")
    
    print(f"{Colors.YELLOW}Default Accounts:{Colors.ENDC}")
    print(f"  {Colors.BOLD}Admin:{Colors.ENDC} admin@primetrade.com / Admin@123")
    print(f"  {Colors.BOLD}User:{Colors.ENDC} user@primetrade.com / User@123\n")
    
    print(f"{Colors.RED}Press Ctrl+C to stop all servers{Colors.ENDC}\n")

def main():
    """Main launcher function"""
    print_banner()
    
    # Check Python version
    check_python_version()
    
    # Check Node.js installation
    if not check_node_installed():
        sys.exit(1)
    
    # Install Python dependencies
    if not install_python_dependencies():
        sys.exit(1)
    
    # Install Node.js dependencies
    if not install_node_dependencies():
        sys.exit(1)
    
    # Initialize database
    if not initialize_database():
        sys.exit(1)
    
    # Start backend server
    if not start_backend():
        sys.exit(1)
    
    # Start frontend server
    frontend_process = start_frontend()
    if not frontend_process:
        sys.exit(1)
    
    # Open browser
    open_browser()
    
    # Print final info
    print_final_info()
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Shutting down servers...{Colors.ENDC}")
        if frontend_process:
            frontend_process.terminate()
        print_success("Servers stopped successfully")
        print(f"{Colors.CYAN}Thank you for using PrimeTrade!{Colors.ENDC}\n")

if __name__ == '__main__':
    main()
