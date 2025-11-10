import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Interceptor para agregar el token a las peticiones
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Interceptor para manejar errores de autenticación
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// Funciones de autenticación
export const authAPI = {
  register: async (userData) => {
    const response = await api.post('/auth/register', userData)
    return response.data
  },
  login: async (credentials) => {
    const response = await api.post('/auth/login', credentials)
    return response.data
  },
  getMe: async () => {
    const response = await api.get('/auth/me')
    return response.data
  },
}

// Funciones de productos
export const productsAPI = {
  getAll: async () => {
    const response = await api.get('/products')
    return response.data
  },
  getById: async (id) => {
    const response = await api.get(`/products/${id}`)
    return response.data
  },
}

// Funciones de pedidos
export const ordersAPI = {
  create: async (orderData) => {
    const response = await api.post('/orders', orderData)
    return response.data
  },
  getMyOrders: async () => {
    const response = await api.get('/orders')
    return response.data
  },
  getById: async (id) => {
    const response = await api.get(`/orders/${id}`)
    return response.data
  },
}

export default api

