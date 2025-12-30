import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { authService } from '../services/auth';
import { productService } from '../services/products';
import Background3D from '../components/Background3D';
import './Products.css';

export default function Products() {
    const navigate = useNavigate();
    const [user, setUser] = useState(null);
    const [products, setProducts] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');
    const [showModal, setShowModal] = useState(false);
    const [editingProduct, setEditingProduct] = useState(null);
    const [searchTerm, setSearchTerm] = useState('');
    const [selectedCategory, setSelectedCategory] = useState('');
    const [categories, setCategories] = useState([]);

    const [formData, setFormData] = useState({
        name: '',
        description: '',
        price: '',
        category: '',
        stock: '',
        sku: '',
        image_url: '',
    });

    useEffect(() => {
        const currentUser = authService.getCurrentUser();
        setUser(currentUser);
        loadProducts();
        loadCategories();
    }, []);

    const loadProducts = async () => {
        try {
            setLoading(true);
            const data = await productService.getProducts({
                search: searchTerm,
                category: selectedCategory,
            });
            setProducts(data.products);
        } catch (err) {
            setError('Failed to load products');
        } finally {
            setLoading(false);
        }
    };

    const loadCategories = async () => {
        try {
            const data = await productService.getCategories();
            setCategories(data.categories);
        } catch (err) {
            console.error('Failed to load categories');
        }
    };

    useEffect(() => {
        loadProducts();
    }, [searchTerm, selectedCategory]);

    const handleInputChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value,
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');

        try {
            if (editingProduct) {
                await productService.updateProduct(editingProduct.id, formData);
                setSuccess('Product updated successfully!');
            } else {
                await productService.createProduct(formData);
                setSuccess('Product created successfully!');
            }

            setShowModal(false);
            resetForm();
            loadProducts();
            loadCategories();

            setTimeout(() => setSuccess(''), 3000);
        } catch (err) {
            setError(err.response?.data?.error || 'Operation failed');
        }
    };

    const handleEdit = (product) => {
        setEditingProduct(product);
        setFormData({
            name: product.name,
            description: product.description || '',
            price: product.price,
            category: product.category,
            stock: product.stock,
            sku: product.sku,
            image_url: product.image_url || '',
        });
        setShowModal(true);
    };

    const handleDelete = async (productId) => {
        if (!window.confirm('Are you sure you want to delete this product?')) {
            return;
        }

        try {
            await productService.deleteProduct(productId);
            setSuccess('Product deleted successfully!');
            loadProducts();
            loadCategories();
            setTimeout(() => setSuccess(''), 3000);
        } catch (err) {
            setError(err.response?.data?.error || 'Failed to delete product');
        }
    };

    const resetForm = () => {
        setFormData({
            name: '',
            description: '',
            price: '',
            category: '',
            stock: '',
            sku: '',
            image_url: '',
        });
        setEditingProduct(null);
    };

    const handleCloseModal = () => {
        setShowModal(false);
        resetForm();
        setError('');
    };

    const handleLogout = () => {
        authService.logout();
        navigate('/login');
    };

    if (!user) return null;

    return (
        <div className="products-container">
            <Background3D />

            <nav className="navbar glass-card">
                <div className="navbar-content">
                    <h2 className="navbar-brand gradient-text">PrimeTrade</h2>
                    <div className="navbar-actions">
                        <button onClick={() => navigate('/dashboard')} className="btn btn-outline">
                            Dashboard
                        </button>
                        <button onClick={handleLogout} className="btn btn-outline">
                            Logout
                        </button>
                    </div>
                </div>
            </nav>

            <div className="products-content container">
                <div className="products-header">
                    <h1 className="products-title gradient-text">Products</h1>
                    {user.role === 'admin' && (
                        <button
                            onClick={() => {
                                resetForm();
                                setShowModal(true);
                            }}
                            className="btn btn-primary"
                        >
                            + Add Product
                        </button>
                    )}
                </div>

                {success && (
                    <div className="alert alert-success">
                        <span>✓</span>
                        <span>{success}</span>
                    </div>
                )}

                {error && !showModal && (
                    <div className="alert alert-error">
                        <span>⚠️</span>
                        <span>{error}</span>
                    </div>
                )}

                <div className="filters-section glass-card">
                    <input
                        type="text"
                        className="input-field"
                        placeholder="Search products..."
                        value={searchTerm}
                        onChange={(e) => setSearchTerm(e.target.value)}
                    />
                    <select
                        className="input-field"
                        value={selectedCategory}
                        onChange={(e) => setSelectedCategory(e.target.value)}
                    >
                        <option value="">All Categories</option>
                        {categories.map((cat) => (
                            <option key={cat} value={cat}>
                                {cat}
                            </option>
                        ))}
                    </select>
                </div>

                {loading ? (
                    <div className="flex-center" style={{ minHeight: '400px' }}>
                        <div className="spinner"></div>
                    </div>
                ) : products.length === 0 ? (
                    <div className="empty-state glass-card">
                        <div className="empty-icon">📦</div>
                        <h3>No products found</h3>
                        <p>Try adjusting your search or filters</p>
                    </div>
                ) : (
                    <div className="products-grid grid grid-3">
                        {products.map((product) => (
                            <div key={product.id} className="product-card glass-card fade-in">
                                {product.image_url && (
                                    <div className="product-image">
                                        <img src={product.image_url} alt={product.name} />
                                    </div>
                                )}
                                <div className="product-content">
                                    <h3 className="product-name">{product.name}</h3>
                                    <p className="product-category">{product.category}</p>
                                    <p className="product-description">{product.description}</p>

                                    <div className="product-details">
                                        <div className="product-price">${product.price.toFixed(2)}</div>
                                        <div className="product-stock">
                                            Stock: <span>{product.stock}</span>
                                        </div>
                                    </div>

                                    <div className="product-meta">
                                        <small>SKU: {product.sku}</small>
                                        {product.creator && (
                                            <small>By: {product.creator.username}</small>
                                        )}
                                    </div>

                                    {user.role === 'admin' && (
                                        <div className="product-actions">
                                            <button
                                                onClick={() => handleEdit(product)}
                                                className="btn btn-secondary btn-sm"
                                            >
                                                Edit
                                            </button>
                                            <button
                                                onClick={() => handleDelete(product.id)}
                                                className="btn btn-outline btn-sm"
                                            >
                                                Delete
                                            </button>
                                        </div>
                                    )}
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>

            {showModal && (
                <div className="modal-overlay" onClick={handleCloseModal}>
                    <div className="modal-content glass-card" onClick={(e) => e.stopPropagation()}>
                        <div className="modal-header">
                            <h2>{editingProduct ? 'Edit Product' : 'Add New Product'}</h2>
                            <button className="modal-close" onClick={handleCloseModal}>
                                ×
                            </button>
                        </div>

                        {error && (
                            <div className="alert alert-error">
                                <span>⚠️</span>
                                <span>{error}</span>
                            </div>
                        )}

                        <form onSubmit={handleSubmit} className="modal-form">
                            <div className="form-group">
                                <label htmlFor="name">Product Name *</label>
                                <input
                                    type="text"
                                    id="name"
                                    name="name"
                                    className="input-field"
                                    value={formData.name}
                                    onChange={handleInputChange}
                                    required
                                />
                            </div>

                            <div className="form-group">
                                <label htmlFor="description">Description</label>
                                <textarea
                                    id="description"
                                    name="description"
                                    className="input-field"
                                    rows="3"
                                    value={formData.description}
                                    onChange={handleInputChange}
                                />
                            </div>

                            <div className="form-row">
                                <div className="form-group">
                                    <label htmlFor="price">Price *</label>
                                    <input
                                        type="number"
                                        id="price"
                                        name="price"
                                        className="input-field"
                                        step="0.01"
                                        min="0"
                                        value={formData.price}
                                        onChange={handleInputChange}
                                        required
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="stock">Stock *</label>
                                    <input
                                        type="number"
                                        id="stock"
                                        name="stock"
                                        className="input-field"
                                        min="0"
                                        value={formData.stock}
                                        onChange={handleInputChange}
                                        required
                                    />
                                </div>
                            </div>

                            <div className="form-row">
                                <div className="form-group">
                                    <label htmlFor="category">Category *</label>
                                    <input
                                        type="text"
                                        id="category"
                                        name="category"
                                        className="input-field"
                                        value={formData.category}
                                        onChange={handleInputChange}
                                        required
                                    />
                                </div>

                                <div className="form-group">
                                    <label htmlFor="sku">SKU *</label>
                                    <input
                                        type="text"
                                        id="sku"
                                        name="sku"
                                        className="input-field"
                                        value={formData.sku}
                                        onChange={handleInputChange}
                                        required
                                        disabled={!!editingProduct}
                                    />
                                </div>
                            </div>

                            <div className="form-group">
                                <label htmlFor="image_url">Image URL</label>
                                <input
                                    type="url"
                                    id="image_url"
                                    name="image_url"
                                    className="input-field"
                                    value={formData.image_url}
                                    onChange={handleInputChange}
                                />
                            </div>

                            <div className="modal-actions">
                                <button type="button" onClick={handleCloseModal} className="btn btn-outline">
                                    Cancel
                                </button>
                                <button type="submit" className="btn btn-primary">
                                    {editingProduct ? 'Update Product' : 'Create Product'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </div>
    );
}
