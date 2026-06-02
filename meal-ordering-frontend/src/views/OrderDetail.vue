<template>
  <div class="order-detail-page">
    <h2>📋 订单详情</h2>

    <div v-if="order" class="order-content">
      <!-- 订单状态 -->
      <div class="status-section">
        <el-steps :active="getActiveStep(order.status)" finish-status="success">
          <el-step title="待确认" description="订单已提交" />
          <el-step title="已确认" description="商家已确认" />
          <el-step title="准备中" description="正在准备菜品" />
          <el-step title="已完成" description="订单已完成" />
        </el-steps>
      </div>

      <!-- 订单信息 -->
      <div class="info-section">
        <h3>订单信息</h3>
        <div class="info-grid">
          <div class="info-item">
            <span class="label">订单号：</span>
            <span class="value">{{ order.order_no }}</span>
          </div>
          <div class="info-item">
            <span class="label">下单时间：</span>
            <span class="value">{{ formatTime(order.created_at) }}</span>
          </div>
          <div class="info-item" v-if="order.people_count">
            <span class="label">用餐人数：</span>
            <span class="value">{{ order.people_count }}人</span>
          </div>
          <div class="info-item" v-if="order.dining_time">
            <span class="label">用餐时间：</span>
            <span class="value">{{ formatTime(order.dining_time) }}</span>
          </div>
          <div class="info-item" v-if="order.contact_name">
            <span class="label">联系人：</span>
            <span class="value">{{ order.contact_name }}</span>
          </div>
          <div class="info-item" v-if="order.contact_phone">
            <span class="label">联系电话：</span>
            <span class="value">{{ order.contact_phone }}</span>
          </div>
        </div>
      </div>

      <!-- 菜品列表 -->
      <div class="items-section">
        <h3>菜品详情</h3>
        <el-table :data="order.items" stripe>
          <el-table-column prop="name" label="菜品名称">
            <template #default="{ row }">
              {{ row.name || `菜品${row.menu_id}` }}
            </template>
          </el-table-column>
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
      <div class="remark-section" v-if="order.remark">
        <h3>订单备注</h3>
        <p>{{ order.remark }}</p>
      </div>

      <!-- 总计 -->
      <div class="total-section">
        <div class="total-row">
          <span>菜品总数：</span>
          <span>{{ getTotalQuantity(order.items) }}件</span>
        </div>
        <div class="total-row">
          <span>订单总计：</span>
          <span class="total-amount">¥{{ order.total_amount.toFixed(2) }}</span>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="actions">
        <el-button @click="goBack">返回列表</el-button>
        <el-button
          v-if="order.status === 'pending'"
          type="primary"
          @click="confirmOrder"
        >
          确认订单
        </el-button>
        <el-button
          v-if="order.status === 'confirmed'"
          type="warning"
          @click="preparingOrder"
        >
          开始准备
        </el-button>
        <el-button
          v-if="order.status === 'preparing'"
          type="success"
          @click="completeOrder"
        >
          完成订单
        </el-button>
        <el-button
          v-if="order.status === 'pending'"
          type="danger"
          @click="cancelOrder"
        >
          取消订单
        </el-button>
      </div>
    </div>

    <!-- 加载状态 -->
    <div v-else-if="loading" class="loading">
      <el-icon class="is-loading"><Loading /></el-icon>
      <span>加载中...</span>
    </div>

    <!-- 空状态 -->
    <el-empty v-else description="订单不存在" />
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

const order = ref(null)
const loading = ref(false)

// 获取活跃步骤
const getActiveStep = (status) => {
  const steps = {
    pending: 0,
    confirmed: 1,
    preparing: 2,
    completed: 3
  }
  return steps[status] || 0
}

// 格式化时间
const formatTime = (time) => {
  if (!time) return ''
  const date = new Date(time)
  return date.toLocaleString('zh-CN')
}

// 获取总数量
const getTotalQuantity = (items) => {
  return items.reduce((sum, item) => sum + item.quantity, 0)
}

// 返回列表
const goBack = () => {
  router.push('/orders')
}

// 确认订单
const confirmOrder = async () => {
  try {
    await ElMessageBox.confirm('确定要确认这个订单吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })

    await orderStore.updateOrderStatus(order.value.id, 'confirmed')
    order.value.status = 'confirmed'
    ElMessage.success('订单已确认')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('确认失败')
    }
  }
}

// 开始准备
const preparingOrder = async () => {
  try {
    await ElMessageBox.confirm('确定要开始准备这个订单吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })

    await orderStore.updateOrderStatus(order.value.id, 'preparing')
    order.value.status = 'preparing'
    ElMessage.success('订单已开始准备')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

// 完成订单
const completeOrder = async () => {
  try {
    await ElMessageBox.confirm('确定要完成这个订单吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'info'
    })

    await orderStore.updateOrderStatus(order.value.id, 'completed')
    order.value.status = 'completed'
    ElMessage.success('订单已完成')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

// 取消订单
const cancelOrder = async () => {
  try {
    await ElMessageBox.confirm('确定要取消这个订单吗？此操作不可恢复。', '警告', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })

    await orderStore.deleteOrder(order.value.id)
    ElMessage.success('订单已取消')
    router.push('/orders')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('取消失败')
    }
  }
}

onMounted(async () => {
  const orderId = route.params.id
  if (orderId) {
    loading.value = true
    try {
      order.value = await orderStore.fetchOrder(orderId)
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
.order-detail-page {
  padding-bottom: 20px;
}

.order-detail-page h2 {
  font-size: 24px;
  color: #333;
  margin-bottom: 24px;
}

.order-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.status-section {
  padding: 24px;
  background: #fff;
  border-radius: 8px;
}

.info-section,
.items-section,
.remark-section {
  padding: 24px;
  background: #fff;
  border-radius: 8px;
}

.info-section h3,
.items-section h3,
.remark-section h3 {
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

.total-section {
  padding: 24px;
  background: #fff;
  border-radius: 8px;
  text-align: right;
}

.total-row {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  margin-bottom: 12px;
  font-size: 16px;
}

.total-row:last-child {
  margin-bottom: 0;
}

.total-amount {
  font-size: 28px;
  font-weight: bold;
  color: #f56c6c;
  margin-left: 16px;
}

.actions {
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
