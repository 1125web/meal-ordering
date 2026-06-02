<template>
  <div class="menu-item">
    <div class="item-image">
      <img v-if="menu.image_url" :src="menu.image_url" :alt="menu.name" />
      <div v-else class="placeholder-image">🍽️</div>
      <el-tag v-if="menu.is_recommended" class="recommended-tag" type="danger" size="small">
        推荐
      </el-tag>
    </div>

    <div class="item-content">
      <div class="item-header">
        <h3>{{ menu.name }}</h3>
        <span class="price">¥{{ menu.price.toFixed(2) }}</span>
      </div>

      <p class="description" v-if="menu.description">{{ menu.description }}</p>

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

      <div class="item-footer">
        <div class="quantity-control" v-if="showQuantity">
          <el-button size="small" circle @click.stop="decreaseQuantity">
            <el-icon><Minus /></el-icon>
          </el-button>
          <span class="quantity">{{ quantity }}</span>
          <el-button size="small" circle @click.stop="increaseQuantity">
            <el-icon><Plus /></el-icon>
          </el-button>
        </div>

        <el-button
          type="primary"
          size="small"
          @click.stop="addToCart"
          :disabled="!menu.is_available"
        >
          {{ menu.is_available ? '加入购物车' : '已售罄' }}
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Minus, Plus } from '@element-plus/icons-vue'

const props = defineProps({
  menu: {
    type: Object,
    required: true
  },
  showQuantity: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['add-to-cart'])

const quantity = ref(1)

// 解析标签
const parseTags = (tags) => {
  if (!tags) return []
  return tags.split(',').map(tag => tag.trim()).filter(tag => tag)
}

// 增加数量
const increaseQuantity = () => {
  quantity.value++
}

// 减少数量
const decreaseQuantity = () => {
  if (quantity.value > 1) {
    quantity.value--
  }
}

// 添加到购物车
const addToCart = () => {
  emit('add-to-cart', props.menu, quantity.value)
  quantity.value = 1
}
</script>

<style scoped>
.menu-item {
  display: flex;
  flex-direction: column;
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  transition: all 0.3s;
}

.menu-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.item-image {
  position: relative;
  width: 100%;
  height: 160px;
  overflow: hidden;
}

.item-image img {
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
  background: #f5f5f5;
  font-size: 48px;
}

.recommended-tag {
  position: absolute;
  top: 8px;
  right: 8px;
}

.item-content {
  padding: 16px;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 8px;
}

.item-header h3 {
  font-size: 16px;
  color: #333;
  margin: 0;
}

.price {
  font-size: 18px;
  font-weight: bold;
  color: #f56c6c;
}

.description {
  font-size: 12px;
  color: #999;
  margin-bottom: 8px;
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  margin-bottom: 12px;
}

.item-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.quantity-control {
  display: flex;
  align-items: center;
  gap: 8px;
}

.quantity {
  font-size: 16px;
  font-weight: bold;
  min-width: 24px;
  text-align: center;
}
</style>
