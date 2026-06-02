<template>
  <div class="order-page">
    <h2>📋 订单确认</h2>

    <div v-if="currentOrder" class="order-content">
      <!-- 订单信息 -->
      <div class="order-section">
        <h3>订单信息</h3>
        <div class="info-grid">
          <div class="info-item">
            <span class="label">订单号：</span>
            <span class="value">{{ currentOrder.order_no }}</span>
          </div>
          <div class="info-item">
            <span class="label">订单状态：</span>
            <el-tag :type="getStatusType(currentOrder.status)">
              {{ getStatusText(currentOrder.status) }}
            </el-tag>
          </div>
          <div class="info-item">
            <span class="label">下单时间：</span>
            <span class="value">{{ formatTime(currentOrder.created_at) }}</span>
          </div>
          <div class="info-item" v-if="currentOrder.people_count">
            <span class="label">用餐人数：</span>
            <span class="value">{{ currentOrder.people_count }}人</span>
          </div>
          <div class="info-item" v-if="currentOrder.dining_time">
            <span class="label">用餐时间：</span>
            <span class="value">{{ formatTime(currentOrder.dining_time) }}</span>
          </div>
          <div class="info-item" v-if="currentOrder.contact_name">
            <span class="label">联系人：</span>
            <span class="value">{{ currentOrder.contact_name }}</span>
          </div>
          <div class="info-item" v-if="currentOrder.contact_phone">
            <span class="label">联系电话：</span>
            <span class="value">{{ currentOrder.contact_phone }}</span>
          </div>
        </div>
      </div>

      <!-- 菜品列表 -->
      <div class="order-section">
        <h3>菜品详情</h3>
        <el-table :data="currentOrder.items" stripe>
          <el-table-column prop="name" label="菜品名称" />
          <el-table-column prop="price" label="单价" width="100">
            <template #default="{ row }">
              ¥{{ row.price.toFixed(2) }}
            </template>
          </el-table-column>
          <el-table-column prop="quantity" label="数量" width="80" />
          <el-table-column prop="subtotal" label="小计" width="100">
            <template #default="{ row }">
              ¥{{ row.subtotal.toFixed(2) }}
            </template>
          </el-table-column>
          <el-table-column prop="remark" label="备注" />
        </el-table>
      </div>

      <!-- 订单备注 -->
      <div class="order-section" v-if="currentOrder.remark">
        <h3>订单备注</h3>
        <p>{{ currentOrder.remark }}</p>
      </div>

      <!-- 总计 -->
      <div class="order-total">
        <span>订单总计：</span>
        <span class="total-amount">¥{{ currentOrder.total_amount.toFixed(2) }}</span>
      </div>

      <!-- 操作按钮 -->
      <div class="order-actions">
        <el-button @click="goBack">返回</el-button>
        <el-button
          v-if="currentOrder.status === 'pending'"
          type="primary"
          @click="confirmOrder"
        >
          确认订单
        </el-button>
      </div>
    </div>

    <!-- 加载状态 -->
    <div v-else-if="loading" class="loading">
      <el-icon class="is-loading"><Loading /></el-icon>
      <span>加载中...</span>
    </div>

    <!-- 空状态 -->
    <el-empty v-else description="暂无订单" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useOrderStore } from '../stores/order'
import { Loading } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()
const route = useRoute()
const orderStore = useOrderStore()

const currentOrder = ref(null)
const loading = ref(false)

// 获取状态类型
const getStatusType = (status) => {
  const types = {
    pending: 'warning',
    confirmed: 'primary',
    preparing: 'info',
    completed: 'success'
  }
  return types[status] || 'info'
}

// 获取状态文本
const getStatusText = (status) => {
  const texts = {
    pending: '待确认',
    confirmed: '已确认',
    preparing: '准备中',
    completed: '已完成'
  }
  return texts[status] || status
}

// 格式化时间
const formatTime = (time) => {
  if (!time) return ''
  const date = new Date(time)
  return date.toLocaleString('zh-CN')
}

// 返回
const goBack = () => {
  router.back()
}

// 确认订单
const confirmOrder = async () => {
  try {
    await ElMessageBox.confirm('确定要确认这个订单吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })

    await orderStore.updateOrderStatus(currentOrder.value.id, 'confirmed')
    currentOrder.value.status = 'confirmed'
    ElMessage.success('订单已确认')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('确认失败')
    }
  }
}

onMounted(async () => {
  const orderId = route.params.id
  if (orderId) {
    loading.value = true
    try {
      currentOrder.value = await orderStore.fetchOrder(orderId)
    } catch (error) {
      console.error('Failed to fetch order:', error)
      ElMessage.error('获取订单失败')
    } finally {
      loading.value = false
    }
  }
})
</script>

<style scoped>
.order-page {
  padding-bottom: 20px;
}

.order-page h2 {
  font-size: 24px;
  color: #333;
  margin-bottom: 24px;
}

.order-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.order-section {
  padding: 24px;
  background: #fff;
  border-radius: 8px;
}

.order-section h3 {
  font-size: 18px;
  color: #333;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid #eee;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.info-item {
  display: flex;
  align-items: center;
}

.info-item .label {
  color: #666;
  margin-right: 8px;
}

.info-item .value {
  color: #333;
}

.order-total {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  padding: 24px;
  background: #fff;
  border-radius: 8px;
  font-size: 18px;
}

.total-amount {
  font-size: 28px;
  font-weight: bold;
  color: #f56c6c;
  margin-left: 16px;
}

.order-actions {
  display: flex;
  justify-content: flex-end;
  gap: 16px;
}

.loading {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px;
  color: #666;
}

.loading .el-icon {
  font-size: 32px;
  margin-bottom: 16px;
}
</style>
