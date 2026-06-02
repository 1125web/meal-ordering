import { defineStore } from 'pinia'
import { ref } from 'vue'
import { menuApi } from '../api'

export const useMenuStore = defineStore('menu', () => {
  // 菜单列表
  const menus = ref([])
  // 分类列表
  const categories = ref([])
  // 推荐菜品
  const recommended = ref([])
  // 加载状态
  const loading = ref(false)
  // 当前分类
  const currentCategory = ref('')
  // 搜索关键词
  const keyword = ref('')
  // 分页信息
  const pagination = ref({
    page: 1,
    pageSize: 20,
    total: 0
  })

  // 获取菜单列表
  const fetchMenus = async (params = {}) => {
    loading.value = true
    try {
      const response = await menuApi.getMenus({
        page: pagination.value.page,
        page_size: pagination.value.pageSize,
        category: currentCategory.value || undefined,
        keyword: keyword.value || undefined,
        ...params
      })
      menus.value = response.items
      pagination.value.total = response.total
    } catch (error) {
      console.error('Failed to fetch menus:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // 获取分类
  const fetchCategories = async () => {
    try {
      const response = await menuApi.getCategories()
      categories.value = response
    } catch (error) {
      console.error('Failed to fetch categories:', error)
    }
  }

  // 获取推荐菜品
  const fetchRecommended = async (limit = 10) => {
    try {
      const response = await menuApi.getRecommended(limit)
      recommended.value = response
    } catch (error) {
      console.error('Failed to fetch recommended:', error)
    }
  }

  // 设置当前分类
  const setCategory = (category) => {
    currentCategory.value = category
    pagination.value.page = 1
    fetchMenus()
  }

  // 设置搜索关键词
  const setKeyword = (kw) => {
    keyword.value = kw
    pagination.value.page = 1
    fetchMenus()
  }

  // 设置页码
  const setPage = (page) => {
    pagination.value.page = page
    fetchMenus()
  }

  // 重置筛选
  const resetFilters = () => {
    currentCategory.value = ''
    keyword.value = ''
    pagination.value.page = 1
    fetchMenus()
  }

  return {
    menus,
    categories,
    recommended,
    loading,
    currentCategory,
    keyword,
    pagination,
    fetchMenus,
    fetchCategories,
    fetchRecommended,
    setCategory,
    setKeyword,
    setPage,
    resetFilters
  }
})
