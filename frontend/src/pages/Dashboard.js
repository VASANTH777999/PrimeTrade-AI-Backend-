import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { authService } from '../services/auth';
import Background3D from '../components/Background3D';
import './Dashboard.css';

export default function Dashboard() {
    const navigate = useNavigate();
    const [user, setUser] = useState(null);

    useEffect(() => {
        const currentUser = authService.getCurrentUser();
        setUser(currentUser);
    }, []);

    const handleLogout = () => {
        authService.logout();
        navigate('/login');
    };

    if (!user) {
        return (
            <div className="dashboard-container">
                <Background3D />
                <div className="flex-center" style={{ minHeight: '100vh' }}>
                    <div className="spinner"></div>
                </div>
            </div>
        );
    }

    return (
        <div className="dashboard-container">
            <Background3D />

            <nav className="navbar glass-card">
                <div className="navbar-content">
                    <h2 className="navbar-brand gradient-text">PrimeTrade</h2>
                    <div className="navbar-actions">
                        <span className="user-info">
                            {user.username} ({user.role})
                        </span>
                        <button onClick={handleLogout} className="btn btn-outline">
                            Logout
                        </button>
                    </div>
                </div>
            </nav>

            <div className="dashboard-content container">
                <div className="welcome-section fade-in">
                    <h1 className="dashboard-title">
                        Welcome back, <span className="gradient-text">{user.username}</span>! 👋
                    </h1>
                    <p className="dashboard-subtitle">
                        Manage your trading products and explore the marketplace
                    </p>
                </div>

                <div className="dashboard-grid grid grid-3">
                    <div className="dashboard-card glass-card fade-in" style={{ animationDelay: '0.1s' }}>
                        <div className="card-icon">📦</div>
                        <h3>Products</h3>
                        <p>Browse and manage trading products</p>
                        <button
                            onClick={() => navigate('/products')}
                            className="btn btn-primary"
                            style={{ marginTop: '16px' }}
                        >
                            View Products
                        </button>
                    </div>

                    <div className="dashboard-card glass-card fade-in" style={{ animationDelay: '0.2s' }}>
                        <div className="card-icon">👤</div>
                        <h3>Profile</h3>
                        <p>View and update your profile</p>
                        <button
                            onClick={() => navigate('/profile')}
                            className="btn btn-secondary"
                            style={{ marginTop: '16px' }}
                        >
                            My Profile
                        </button>
                    </div>

                    {user.role === 'admin' && (
                        <div className="dashboard-card glass-card fade-in" style={{ animationDelay: '0.3s' }}>
                            <div className="card-icon">⚙️</div>
                            <h3>Admin Panel</h3>
                            <p>Manage products and users</p>
                            <button
                                onClick={() => navigate('/products')}
                                className="btn btn-primary"
                                style={{ marginTop: '16px' }}
                            >
                                Manage
                            </button>
                        </div>
                    )}
                </div>

                <div className="stats-section">
                    <h2 className="section-title">Account Information</h2>
                    <div className="stats-grid grid grid-2">
                        <div className="stat-card glass-card">
                            <div className="stat-label">Email</div>
                            <div className="stat-value">{user.email}</div>
                        </div>
                        <div className="stat-card glass-card">
                            <div className="stat-label">Role</div>
                            <div className="stat-value">{user.role.toUpperCase()}</div>
                        </div>
                        <div className="stat-card glass-card">
                            <div className="stat-label">Member Since</div>
                            <div className="stat-value">
                                {new Date(user.created_at).toLocaleDateString()}
                            </div>
                        </div>
                        <div className="stat-card glass-card">
                            <div className="stat-label">Status</div>
                            <div className="stat-value">
                                <span className="status-badge">Active</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
