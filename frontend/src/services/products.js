import api from './api';

export const productService = {
    // Get all products
    getProducts: async (params = {}) => {
        const response = await api.get('/api/v1/products', { params });
        return response.data;
    },

    // Get single product
    getProduct: async (id) => {
        const response = await api.get(`/api/v1/products/${id}`);
        return response.data;
    },

    // Create product (admin only)
    createProduct: async (productData) => {
        const response = await api.post('/api/v1/products', productData);
        return response.data;
    },

    // Update product (admin only)
    updateProduct: async (id, productData) => {
        const response = await api.put(`/api/v1/products/${id}`, productData);
        return response.data;
    },

    // Delete product (admin only)
    deleteProduct: async (id) => {
        const response = await api.delete(`/api/v1/products/${id}`);
        return response.data;
    },

    // Get user's products
    getMyProducts: async (params = {}) => {
        const response = await api.get('/api/v1/products/my-products', { params });
        return response.data;
    },

    // Get categories
    getCategories: async () => {
        const response = await api.get('/api/v1/products/categories');
        return response.data;
    },
};

export default productService;
