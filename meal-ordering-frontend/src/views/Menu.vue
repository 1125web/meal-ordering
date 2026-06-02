<template>
  <div class="menu-page">
    <!-- 左侧分类导航 -->
    <div class="category-sidebar">
      <div
        v-for="cat in categories"
        :key="cat"
        class="category-item"
        :class="{ active: activeCategory === cat }"
        @click="handleCategoryChange(cat)"
        :style="{ fontSize: fontSize }"
      >
        <span class="category-icon" :style="{ fontSize: iconSize }">{{ getCategoryIcon(cat) }}</span>
        <span class="category-name">{{ cat }}</span>
      </div>
    </div>

    <!-- 右侧商品列表 -->
    <div class="menu-content">
      <!-- 搜索栏 -->
      <div class="search-bar">
        <el-input
          v-model="searchKeyword"
          placeholder="搜索菜品..."
          clearable
          @keyup.enter="handleSearch"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>
      </div>

      <!-- 当前分类标题 -->
      <div class="category-title">
        <h2>{{ getCategoryTitle() }}</h2>
        <span class="item-count">{{ menuStore.menus.length }}个商品</span>
      </div>

      <!-- 菜品列表 -->
      <div class="menu-list" v-loading="menuStore.loading">
        <div
          v-for="menu in menuStore.menus"
          :key="menu.id"
          class="menu-card"
          :style="{ height: cardHeight }"
        >
          <!-- 菜品图片 -->
          <div class="card-image" :style="{ width: cardImageSize, height: cardImageSize }">
            <img v-if="menu.image_url" :src="menu.image_url" :alt="menu.name" />
            <div v-else class="placeholder-image">
              <span :style="{ fontSize: iconSize }">{{ getCategoryIcon(menu.category) }}</span>
            </div>
            <el-tag v-if="menu.is_recommended" class="recommended-tag" type="danger" size="small">
              推荐
            </el-tag>
          </div>

          <!-- 菜品信息 -->
          <div class="card-content">
            <h3 class="item-name" :style="{ fontSize: isSmallMobile ? '13px' : isMobile ? '14px' : '16px' }">{{ menu.name }}</h3>
            <p class="item-desc" v-if="menu.description">{{ menu.description }}</p>

            <!-- 口味标签 -->
            <div class="tags" v-if="menu.taste_tags">
              <el-tag
                v-for="tag in parseTags(menu.taste_tags)"
                :key="tag"
                size="small"
                type="info"
              >
                {{ tag }}
              </el-tag>
            </div>

            <!-- 价格和添加按钮 -->
            <div class="card-footer">
              <div class="price">
                <span class="symbol">¥</span>
                <span class="amount" :style="{ fontSize: isSmallMobile ? '15px' : isMobile ? '16px' : '18px' }">{{ menu.price.toFixed(2) }}</span>
              </div>
              <el-button
                type="primary"
                circle
                size="small"
                @click="handleAddToCart(menu)"
                :disabled="!menu.is_available"
              >
                <el-icon><Plus /></el-icon>
              </el-button>
            </div>
          </div>
        </div>

        <!-- 空状态 -->
        <el-empty v-if="!menuStore.loading && menuStore.menus.length === 0" description="暂无菜品" />
      </div>
    </div>

    <!-- 购物车栏 - 固定在菜品选择上方 -->
    <div class="cart-bar" v-if="cartStore.totalItems > 0" @click="goToCart">
      <div class="cart-left">
        <div class="cart-icon-wrapper">
          <el-icon class="cart-icon"><ShoppingCart /></el-icon>
          <span class="cart-badge">{{ cartStore.totalItems }}</span>
        </div>
        <div class="cart-info">
          <span class="cart-total">¥{{ cartStore.totalAmount.toFixed(2) }}</span>
        </div>
      </div>
      <el-button type="primary" class="checkout-btn">
        去结算
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useMenuStore } from '../stores/menu'
import { useCartStore } from '../stores/cart'
import { Search, Plus, ShoppingCart } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const menuStore = useMenuStore()
const cartStore = useCartStore()

const activeCategory = ref('')
const searchKeyword = ref('')
const categories = ref([])

// 响应式屏幕尺寸
const windowWidth = ref(window.innerWidth)
const windowHeight = ref(window.innerHeight)

// 计算是否为移动设备
const isMobile = computed(() => windowWidth.value <= 768)
const isSmallMobile = computed(() => windowWidth.value <= 480)

// 动态计算尺寸
const cardHeight = computed(() => {
  if (isSmallMobile.value) return '120px'
  if (isMobile.value) return '130px'
  return '120px'
})

const cardImageSize = computed(() => {
  if (isSmallMobile.value) return '100px'
  if (isMobile.value) return '110px'
  return '120px'
})

const iconSize = computed(() => {
  if (isSmallMobile.value) return '20px'
  if (isMobile.value) return '24px'
  return '32px'
})

const fontSize = computed(() => {
  if (isSmallMobile.value) return '11px'
  if (isMobile.value) return '12px'
  return '14px'
})

// 监听窗口大小变化
const handleResize = () => {
  windowWidth.value = window.innerWidth
  windowHeight.value = window.innerHeight
}

onMounted(() => {
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
})

// 获取分类图标
const getCategoryIcon = (category) => {
  const icons = {
    '凉菜': '🥒',
    '热菜': '🍳',
    '汤品': '🍲',
    '主食': '🍚',
    '饮品': '🥤'
  }
  return icons[category] || '🍴'
}

// 获取分类标题
const getCategoryTitle = () => {
  return activeCategory.value || (categories.value.length > 0 ? categories.value[0] : '菜品')
}

// 解析标签
const parseTags = (tags) => {
  if (!tags) return []
  return tags.split(',').map(tag => tag.trim()).filter(tag => tag)
}

// 分类变化
const handleCategoryChange = (category) => {
  activeCategory.value = category
  menuStore.setCategory(category)
}

// 搜索
const handleSearch = () => {
  menuStore.setKeyword(searchKeyword.value)
}

// 添加到购物车
const handleAddToCart = (menu) => {
  cartStore.addItem(menu)
  ElMessage.success({
    message: `已添加 ${menu.name}`,
    duration: 1500,
    showClose: false
  })
}

// 跳转到购物车
const goToCart = () => {
  router.push('/cart')
}

onMounted(async () => {
  try {
    await menuStore.fetchCategories()
    categories.value = menuStore.categories
    // 默认选中第一个分类
    if (categories.value.length > 0) {
      activeCategory.value = categories.value[0]
      menuStore.setCategory(categories.value[0])
    }
    await menuStore.fetchMenus()
  } catch (error) {
    console.error('Failed to load menus:', error)
  }
})
</script>

<style scoped>
.menu-page {
  display: flex;
  min-height: 100vh;
  height: 100%;
  background: #f5f5f5;
  position: relative;
  padding-left: 110px;
}

/* 确保菜品列表可以滚动 */
.menu-list::-webkit-scrollbar {
  width: 6px;
}

.menu-list::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 3px;
}

.menu-list::-webkit-scrollbar-track {
  background: transparent;
}

/* 左侧分类导航 - 固定位置 */
.category-sidebar {
  position: fixed;
  top: 50px;
  left: 0;
  width: 110px;
  height: calc(100vh - 110px);
  background: #fff;
  overflow-y: auto;
  flex-shrink: 0;
  border-right: 1px solid #eee;
  display: flex;
  flex-direction: column;
  z-index: 99;
}

.category-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px 8px;
  cursor: pointer;
  transition: all 0.3s;
  border-left: 3px solid transparent;
  flex: 1;
  min-height: 80px;
}

.category-item:hover {
  background: #f5f5f5;
}

.category-item.active {
  background: #fff;
  border-left-color: #409eff;
}

.category-item.active .category-name {
  color: #409eff;
  font-weight: bold;
}

.category-icon {
  font-size: 32px;
  margin-bottom: 8px;
}

.category-name {
  font-size: 14px;
  color: #666;
  text-align: center;
  white-space: nowrap;
}

/* 右侧商品列表 */
.menu-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-width: 0;
  height: 100%;
}

.search-bar {
  padding: 12px 16px;
  background: #fff;
  border-bottom: 1px solid #eee;
  flex-shrink: 0;
}

.category-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background: #fff;
  border-bottom: 1px solid #eee;
  flex-shrink: 0;
}

.category-title h2 {
  font-size: 18px;
  color: #333;
  margin: 0;
}

.item-count {
  font-size: 12px;
  color: #999;
}

.menu-list {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  padding-bottom: 100px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  -webkit-overflow-scrolling: touch;
  min-height: 0;
  min-width: 0;
}

/* 确保菜品卡片不被压缩 */
.menu-list > .menu-card {
  min-height: 100px;
}

/* 菜品卡片 - 统一尺寸 */
.menu-card {
  display: flex;
  background: #fff;
  border-radius: 12px;
  overflow: hidden;
  transition: all 0.3s;
  flex-shrink: 0;
  width: 100%;
}

.menu-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.card-image {
  position: relative;
  flex-shrink: 0;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.placeholder-image {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.placeholder-image span {
  font-size: 48px;
}

.recommended-tag {
  position: absolute;
  top: 4px;
  left: 4px;
}

.card-content {
  flex: 1;
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
}

.item-name {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.item-desc {
  font-size: 12px;
  color: #999;
  margin: 4px 0 0 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  flex: 1;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-top: 4px;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 8px;
}

.price {
  display: flex;
  align-items: baseline;
}

.price .symbol {
  font-size: 12px;
  color: #f56c6c;
}

.price .amount {
  font-size: 18px;
  font-weight: bold;
  color: #f56c6c;
}

/* 购物车栏 - 固定在底部 */
.cart-bar {
  position: fixed;
  bottom: 70px;
  right: 24px;
  width: 280px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: rgba(51, 51, 51, 0.95);
  z-index: 100;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
}

.cart-bar:hover {
  background: rgba(68, 68, 68, 0.95);
  transform: translateY(-2px);
  box-shadow: 0 6px 24px rgba(0, 0, 0, 0.4);
}

.cart-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.cart-icon-wrapper {
  position: relative;
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, #409eff, #66b1ff);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(64, 158, 255, 0.4);
}

.cart-icon {
  font-size: 18px;
  color: #fff;
}

.cart-badge {
  position: absolute;
  top: -5px;
  right: -5px;
  background: linear-gradient(135deg, #f56c6c, #f78989);
  color: #fff;
  font-size: 10px;
  font-weight: bold;
  min-width: 18px;
  height: 18px;
  border-radius: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 6px rgba(245, 108, 108, 0.5);
  border: 2px solid rgba(51, 51, 51, 0.95);
}

.cart-info {
  display: flex;
  flex-direction: column;
}

.cart-total {
  font-size: 16px;
  font-weight: bold;
  color: #fff;
  letter-spacing: 0.5px;
}

.checkout-btn {
  height: 32px;
  padding: 0 16px;
  font-size: 12px;
  font-weight: bold;
  border-radius: 16px;
  background: linear-gradient(135deg, #409eff, #66b1ff);
  border: none;
  box-shadow: 0 2px 8px rgba(64, 158, 255, 0.4);
  transition: all 0.3s;
}

.checkout-btn:hover {
  background: linear-gradient(135deg, #66b1ff, #79bbff);
  box-shadow: 0 4px 12px rgba(64, 158, 255, 0.5);
  transform: translateY(-1px);
}

/* 手机适配 */
@media screen and (max-width: 768px) {
  .menu-page {
    flex-direction: column !important;
    min-height: calc(100vh - 110px) !important;
    height: 100% !important;
    padding-left: 0 !important;
  }

  /* 分类导航 - 固定在顶部，不可滚动 */
  .category-sidebar {
    position: fixed !important;
    top: 50px !important;
    left: 0 !important;
    right: 0 !important;
    width: 100% !important;
    height: 60px !important;
    flex-direction: row !important;
    overflow: hidden !important;
    border-right: none !important;
    border-bottom: 1px solid #eee !important;
    background: #fff !important;
    z-index: 99 !important;
    display: flex !important;
  }

  .category-item {
    flex: 1 !important;
    min-width: 0 !important;
    height: 100% !important;
    padding: 6px 2px !important;
    border-left: none !important;
    border-bottom: 3px solid transparent !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 2px !important;
    min-height: auto !important;
  }

  .category-item.active {
    border-left-color: transparent !important;
    border-bottom-color: #409eff !important;
  }

  .category-icon {
    font-size: 20px !important;
    margin-bottom: 0 !important;
  }

  .category-name {
    font-size: 11px !important;
    line-height: 1.2 !important;
  }

  /* 菜品列表 */
  .menu-content {
    flex: 1;
    overflow: hidden;
    margin-top: 60px;
  }

  .search-bar {
    position: fixed;
    top: 110px;
    left: 0;
    right: 0;
    padding: 8px 12px;
    background: #fff;
    z-index: 98;
  }

  .category-title {
    padding: 10px 12px;
    margin-top: 50px;
  }

  .category-title h2 {
    font-size: 16px;
  }

  .menu-list {
    padding: 12px;
    padding-bottom: 180px;
    gap: 12px;
  }

  /* 菜品卡片 - 手机适配 */
  .menu-card {
    width: 100%;
    min-height: 100px;
  }

  .card-image {
    width: 100px !important;
    height: 100px !important;
  }

  .placeholder-image span {
    font-size: 36px;
  }

  .card-content {
    padding: 8px 10px;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-width: 0;
    overflow: hidden;
  }

  .item-name {
    font-size: 14px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    margin-bottom: 4px;
  }

  .item-desc {
    font-size: 11px;
    line-height: 1.4;
    -webkit-line-clamp: 3;
    display: -webkit-box;
    -webkit-box-orient: vertical;
    overflow: hidden;
    margin-bottom: 4px;
    word-break: break-all;
  }

  .tags {
    display: flex;
    flex-wrap: wrap;
    gap: 4px;
    margin-bottom: 4px;
  }

  .card-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: auto;
  }

  .price .amount {
    font-size: 16px;
  }

  /* 购物车栏 - 手机适配 */
  .cart-bar {
    width: calc(100% - 24px);
    right: 12px;
    bottom: 70px;
    padding: 8px 12px;
    border-radius: 12px;
  }

  .cart-icon-wrapper {
    width: 36px;
    height: 36px;
  }

  .cart-icon {
    font-size: 16px;
  }

  .cart-badge {
    min-width: 16px;
    height: 16px;
    font-size: 9px;
    top: -4px;
    right: -4px;
  }

  .cart-total {
    font-size: 14px;
  }

  .checkout-btn {
    height: 28px;
    padding: 0 12px;
    font-size: 11px;
  }
}

/* 超小屏幕适配 */
@media screen and (max-width: 480px) {
  .category-item {
    min-width: 70px;
    padding: 8px 8px;
  }

  .category-icon {
    font-size: 20px;
  }

  .category-name {
    font-size: 11px;
  }

  .placeholder-image span {
    font-size: 32px;
  }

  .item-name {
    font-size: 13px;
  }

  .price .amount {
    font-size: 15px;
  }
}
</style>
