import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  // 购物车列表
  const items = ref([])

  // 计算属性
  const totalItems = computed(() => {
    return items.value.reduce((sum, item) => sum + item.quantity, 0)
  })

  const totalAmount = computed(() => {
    return items.value.reduce((sum, item) => sum + item.subtotal, 0)
  })

  // 添加到购物车
  const addItem = (menuItem, quantity = 1, remark = '') => {
    const existingIndex = items.value.findIndex(
      item => item.menu_id === menuItem.id && item.remark === remark
    )

    if (existingIndex > -1) {
      // 已存在，增加数量
      items.value[existingIndex].quantity += quantity
      items.value[existingIndex].subtotal =
        items.value[existingIndex].price * items.value[existingIndex].quantity
    } else {
      // 不存在，添加新项
      items.value.push({
        menu_id: menuItem.id,
        name: menuItem.name,
        price: menuItem.price,
        quantity: quantity,
        subtotal: menuItem.price * quantity,
        remark: remark,
        image_url: menuItem.image_url
      })
    }

    // 保存到本地存储
    saveToLocalStorage()
  }

  // 更新数量
  const updateQuantity = (index, quantity) => {
    if (quantity <= 0) {
      removeItem(index)
      return
    }

    items.value[index].quantity = quantity
    items.value[index].subtotal = items.value[index].price * quantity
    saveToLocalStorage()
  }

  // 更新备注
  const updateRemark = (index, remark) => {
    items.value[index].remark = remark
    saveToLocalStorage()
  }

  // 删除商品
  const removeItem = (index) => {
    items.value.splice(index, 1)
    saveToLocalStorage()
  }

  // 清空购物车
  const clearCart = () => {
    items.value = []
    saveToLocalStorage()
  }

  // 保存到本地存储
  const saveToLocalStorage = () => {
    localStorage.setItem('cart_items', JSON.stringify(items.value))
  }

  // 从本地存储加载
  const loadFromLocalStorage = () => {
    const saved = localStorage.getItem('cart_items')
    if (saved) {
      try {
        items.value = JSON.parse(saved)
      } catch (e) {
        console.error('Failed to load cart from localStorage:', e)
      }
    }
  }

  // 初始化时加载
  loadFromLocalStorage()

  return {
    items,
    totalItems,
    totalAmount,
    addItem,
    updateQuantity,
    updateRemark,
    removeItem,
    clearCart,
    loadFromLocalStorage
  }
})
