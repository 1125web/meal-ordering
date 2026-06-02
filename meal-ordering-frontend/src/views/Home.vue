<template>
  <div class="home">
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

    <!-- 分类入口 -->
    <div class="category-section">
      <h2>菜品分类</h2>
      <div class="category-grid">
        <div
          v-for="cat in categories"
          :key="cat"
          class="category-item"
          @click="goToCategory(cat)"
        >
          <div class="category-icon">{{ getCategoryIcon(cat) }}</div>
          <span>{{ cat }}</span>
        </div>
      </div>
    </div>

    <!-- 推荐菜品 -->
    <div class="recommended-section">
      <h2>推荐菜品</h2>
      <div class="menu-grid">
        <MenuItem
          v-for="menu in recommended"
          :key="menu.id"
          :menu="menu"
          @add-to-cart="handleAddToCart"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useMenuStore } from '../stores/menu'
import { useCartStore } from '../stores/cart'
import { Search } from '@element-plus/icons-vue'
import MenuItem from '../components/MenuItem.vue'

const router = useRouter()
const menuStore = useMenuStore()
const cartStore = useCartStore()

const searchKeyword = ref('')
const categories = ref([])
const recommended = ref([])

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

// 跳转到分类
const goToCategory = (category) => {
  menuStore.setCategory(category)
  router.push('/menu')
}

// 搜索
const handleSearch = () => {
  menuStore.setKeyword(searchKeyword.value)
  router.push('/menu')
}

// 添加到购物车
const handleAddToCart = (menu) => {
  cartStore.addItem(menu)
  ElMessage.success(`已添加 ${menu.name} 到购物车`)
}

onMounted(async () => {
  try {
    await Promise.all([
      menuStore.fetchCategories(),
      menuStore.fetchRecommended()
    ])
    categories.value = menuStore.categories
    recommended.value = menuStore.recommended
  } catch (error) {
    console.error('Failed to load data:', error)
  }
})
</script>

<style scoped>
.home {
  padding-bottom: 20px;
}

.search-bar {
  margin-bottom: 24px;
}

.category-section,
.recommended-section {
  margin-bottom: 32px;
}

.category-section h2,
.recommended-section h2 {
  font-size: 20px;
  color: #333;
  margin-bottom: 16px;
}

.category-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 16px;
}

.category-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 16px;
  background: #fff;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.category-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.category-icon {
  font-size: 32px;
  margin-bottom: 8px;
}

.category-item span {
  font-size: 14px;
  color: #666;
}

.menu-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}

/* 手机适配 */
@media screen and (max-width: 768px) {
  .home {
    padding: 12px;
    padding-bottom: 20px;
  }

  .search-bar {
    margin-bottom: 16px;
  }

  .category-section,
  .recommended-section {
    margin-bottom: 24px;
  }

  .category-section h2,
  .recommended-section h2 {
    font-size: 16px;
    margin-bottom: 12px;
  }

  .category-grid {
    grid-template-columns: repeat(5, 1fr);
    gap: 8px;
  }

  .category-item {
    padding: 10px 4px;
  }

  .category-icon {
    font-size: 24px;
    margin-bottom: 4px;
  }

  .category-item span {
    font-size: 11px;
  }

  .menu-grid {
    grid-template-columns: 1fr;
    gap: 12px;
  }
}
</style>
