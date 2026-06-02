import axios from 'axios'

const apiBaseURL = import.meta.env.VITE_API_BASE_URL
  ? `${import.meta.env.VITE_API_BASE_URL}/api`
  : '/api'

const api = axios.create({
  baseURL: apiBaseURL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

// 菜单API
export const menuApi = {
  // 获取菜单列表
  getMenus(params = {}) {
    return api.get('/menus/', { params })
  },

  // 获取菜品详情
  getMenu(id) {
    return api.get(`/menus/${id}`)
  },

  // 获取推荐菜品
  getRecommended(limit = 10) {
    return api.get('/menus/recommended', { params: { limit } })
  },

  // 获取所有分类
  getCategories() {
    return api.get('/menus/categories')
  },

  // 创建菜品
  createMenu(data) {
    return api.post('/menus/', data)
  },

  // 更新菜品
  updateMenu(id, data) {
    return api.put(`/menus/${id}`, data)
  },

  // 删除菜品
  deleteMenu(id) {
    return api.delete(`/menus/${id}`)
  }
}

// 订单API
export const orderApi = {
  // 获取订单列表
  getOrders(params = {}) {
    return api.get('/orders/', { params })
  },

  // 获取订单详情
  getOrder(id) {
    return api.get(`/orders/${id}`)
  },

  // 根据订单号获取订单
  getOrderByNo(orderNo) {
    return api.get(`/orders/no/${orderNo}`)
  },

  // 创建订单
  createOrder(data) {
    return api.post('/orders/', data)
  },

  // 更新订单
  updateOrder(id, data) {
    return api.put(`/orders/${id}`, data)
  },

  // 更新订单状态
  updateOrderStatus(id, status) {
    return api.put(`/orders/${id}/status`, null, { params: { status } })
  },

  // 删除订单
  deleteOrder(id) {
    return api.delete(`/orders/${id}`)
  },

  // 获取订单统计
  getStatistics() {
    return api.get('/orders/statistics')
  }
}

export default api
