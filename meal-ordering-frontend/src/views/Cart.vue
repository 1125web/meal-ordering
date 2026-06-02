<template>
  <div class="cart-page">
    <h2>🛒 购物车</h2>

    <!-- 空购物车 -->
    <el-empty v-if="cartStore.items.length === 0" description="购物车是空的">
      <el-button type="primary" @click="goToMenu">去点菜</el-button>
    </el-empty>

    <!-- 购物车列表 -->
    <div v-else class="cart-list">
      <div v-for="(item, index) in cartStore.items" :key="index" class="cart-item">
        <div class="item-image">
          <img v-if="item.image_url" :src="item.image_url" :alt="item.name" />
          <div v-else class="placeholder-image">🍽️</div>
        </div>

        <div class="item-info">
          <h3>{{ item.name }}</h3>
          <p class="price">¥{{ item.price.toFixed(2) }}</p>

          <!-- 备注 -->
          <el-input
            v-model="item.remark"
            placeholder="备注（如：少辣、不要香菜）"
            size="small"
            @change="updateRemark(index, item.remark)"
          />
        </div>

        <div class="item-actions">
          <!-- 数量调整 -->
          <div class="quantity-control">
            <el-button
              size="small"
              circle
              @click="decreaseQuantity(index)"
            >
              <el-icon><Minus /></el-icon>
            </el-button>
            <span class="quantity">{{ item.quantity }}</span>
            <el-button
              size="small"
              circle
              @click="increaseQuantity(index)"
            >
              <el-icon><Plus /></el-icon>
            </el-button>
          </div>

          <!-- 小计 -->
          <p class="subtotal">¥{{ item.subtotal.toFixed(2) }}</p>

          <!-- 删除 -->
          <el-button
            type="danger"
            size="small"
            text
            @click="removeItem(index)"
          >
            删除
          </el-button>
        </div>
      </div>

      <!-- 订单备注 -->
      <div class="order-remark">
        <el-input
          v-model="orderForm.remark"
          type="textarea"
          :rows="2"
          placeholder="订单备注（选填）"
        />
      </div>

      <!-- 底部结算 -->
      <div class="cart-footer">
        <div class="total">
          <span>合计：</span>
          <span class="total-amount">¥{{ cartStore.totalAmount.toFixed(2) }}</span>
        </div>
        <el-button type="primary" size="large" @click="submitOrder">
          提交订单
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '../stores/cart'
import { useOrderStore } from '../stores/order'
import { Minus, Plus } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()
const cartStore = useCartStore()
const orderStore = useOrderStore()

const orderForm = reactive({
  remark: ''
})

// 增加数量
const increaseQuantity = (index) => {
  cartStore.updateQuantity(index, cartStore.items[index].quantity + 1)
}

// 减少数量
const decreaseQuantity = (index) => {
  if (cartStore.items[index].quantity > 1) {
    cartStore.updateQuantity(index, cartStore.items[index].quantity - 1)
  } else {
    removeItem(index)
  }
}

// 更新备注
const updateRemark = (index, remark) => {
  cartStore.updateRemark(index, remark)
}

// 删除商品
const removeItem = (index) => {
  ElMessageBox.confirm('确定要删除这个菜品吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    cartStore.removeItem(index)
    ElMessage.success('已删除')
  }).catch(() => {})
}

// 去点菜
const goToMenu = () => {
  router.push('/menu')
}

// 提交订单
const submitOrder = async () => {
  if (cartStore.items.length === 0) {
    ElMessage.warning('购物车是空的')
    return
  }

  try {
    await ElMessageBox.confirm('确定要提交订单吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })

    const orderData = {
      total_amount: cartStore.totalAmount,
      remark: orderForm.remark,
      items: cartStore.items.map(item => ({
        menu_id: item.menu_id,
        quantity: item.quantity,
        price: item.price,
        subtotal: item.subtotal,
        remark: item.remark
      }))
    }

    const order = await orderStore.createOrder(orderData)
    cartStore.clearCart()
    ElMessage.success('订单提交成功！')
    router.push(`/orders/${order.id}`)
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('订单提交失败')
    }
  }
}
</script>

<style scoped>
.cart-page {
  min-height: 100vh;
  padding: 16px;
  padding-bottom: 100px;
  background: #f5f5f5;
}

.cart-page h2 {
  font-size: 24px;
  color: #333;
  margin-bottom: 24px;
}

.cart-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.cart-item {
  display: flex;
  align-items: flex-start;
  padding: 16px;
  background: #fff;
  border-radius: 8px;
  gap: 16px;
}

.item-image {
  width: 80px;
  height: 80px;
  border-radius: 8px;
  overflow: hidden;
  flex-shrink: 0;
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
  font-size: 32px;
}

.item-info {
  flex: 1;
}

.item-info h3 {
  font-size: 16px;
  color: #333;
  margin-bottom: 8px;
}

.item-info .price {
  font-size: 14px;
  color: #f56c6c;
  margin-bottom: 8px;
}

.item-actions {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 8px;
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

.subtotal {
  font-size: 16px;
  font-weight: bold;
  color: #f56c6c;
}

.order-remark {
  padding: 16px;
  background: #fff;
  border-radius: 8px;
}

.cart-footer {
  position: fixed;
  bottom: 60px;
  left: 0;
  right: 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  background: #fff;
  box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.1);
  z-index: 100;
}

.total {
  font-size: 18px;
}

.total-amount {
  font-size: 24px;
  font-weight: bold;
  color: #f56c6c;
}
</style>
