import { defineStore } from 'pinia'
import { ref } from 'vue'
import { orderApi } from '../api'

export const useOrderStore = defineStore('order', () => {
  // 订单列表
  const orders = ref([])
  // 当前订单
  const currentOrder = ref(null)
  // 加载状态
  const loading = ref(false)
  // 统计数据
  const statistics = ref({
    total_orders: 0,
    pending_orders: 0,
    confirmed_orders: 0,
    preparing_orders: 0,
    completed_orders: 0,
    total_amount: 0
  })
  // 分页信息
  const pagination = ref({
    page: 1,
    pageSize: 20,
    total: 0
  })

  // 获取订单列表
  const fetchOrders = async (params = {}) => {
    loading.value = true
    try {
      const response = await orderApi.getOrders({
        page: pagination.value.page,
        page_size: pagination.value.pageSize,
        ...params
      })
      orders.value = response.items
      pagination.value.total = response.total
    } catch (error) {
      console.error('Failed to fetch orders:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // 获取订单详情
  const fetchOrder = async (id) => {
    loading.value = true
    try {
      const response = await orderApi.getOrder(id)
      currentOrder.value = response
      return response
    } catch (error) {
      console.error('Failed to fetch order:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // 创建订单
  const createOrder = async (orderData) => {
    loading.value = true
    try {
      const response = await orderApi.createOrder(orderData)
      // 刷新订单列表
      await fetchOrders()
      return response
    } catch (error) {
      console.error('Failed to create order:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // 更新订单状态
  const updateOrderStatus = async (id, status) => {
    try {
      const response = await orderApi.updateOrderStatus(id, status)
      // 更新本地数据
      const index = orders.value.findIndex(o => o.id === id)
      if (index > -1) {
        orders.value[index] = response
      }
      if (currentOrder.value && currentOrder.value.id === id) {
        currentOrder.value = response
      }
      return response
    } catch (error) {
      console.error('Failed to update order status:', error)
      throw error
    }
  }

  // 删除订单
  const deleteOrder = async (id) => {
    try {
      await orderApi.deleteOrder(id)
      // 从本地移除
      orders.value = orders.value.filter(o => o.id !== id)
      if (currentOrder.value && currentOrder.value.id === id) {
        currentOrder.value = null
      }
    } catch (error) {
      console.error('Failed to delete order:', error)
      throw error
    }
  }

  // 获取统计
  const fetchStatistics = async () => {
    try {
      const response = await orderApi.getStatistics()
      statistics.value = response
    } catch (error) {
      console.error('Failed to fetch statistics:', error)
    }
  }

  // 设置页码
  const setPage = (page) => {
    pagination.value.page = page
    fetchOrders()
  }

  return {
    orders,
    currentOrder,
    loading,
    statistics,
    pagination,
    fetchOrders,
    fetchOrder,
    createOrder,
    updateOrderStatus,
    deleteOrder,
    fetchStatistics,
    setPage
  }
})
