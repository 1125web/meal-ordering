<template>
  <div class="orders-page">
    <h2>📋 我的订单</h2>

    <!-- 统计卡片 - 竖向展示 -->
    <div class="statistics">
      <el-card shadow="hover">
        <div class="stat-grid">
          <div class="stat-item">
            <div class="stat-label">总订单数</div>
            <div class="stat-value">{{ statistics.total_orders }}</div>
          </div>
          <div class="stat-item">
            <div class="stat-label">待确认</div>
            <div class="stat-value">{{ statistics.pending_orders }}</div>
          </div>
          <div class="stat-item">
            <div class="stat-label">已完成</div>
            <div class="stat-value">{{ statistics.completed_orders }}</div>
          </div>
          <div class="stat-item">
            <div class="stat-label">总消费</div>
            <div class="stat-value">¥{{ statistics.total_amount.toFixed(2) }}</div>
          </div>
        </div>
      </el-card>
    </div>

    <!-- 筛选 -->
    <div class="filter-bar">
      <el-select v-model="statusFilter" placeholder="订单状态" clearable @change="handleFilter">
        <el-option label="待确认" value="pending" />
        <el-option label="已确认" value="confirmed" />
        <el-option label="准备中" value="preparing" />
        <el-option label="已完成" value="completed" />
      </el-select>
    </div>

    <!-- 订单列表 -->
    <div class="order-list" v-loading="orderStore.loading">
      <div
        v-for="order in orderStore.orders"
        :key="order.id"
        class="order-card"
        @click="viewOrder(order.id)"
      >
        <div class="order-header">
          <span class="order-no">订单号：{{ order.order_no }}</span>
          <el-tag :type="getStatusType(order.status)" size="small">
            {{ getStatusText(order.status) }}
          </el-tag>
        </div>

        <div class="order-items">
          <div v-for="item in order.items.slice(0, 3)" :key="item.id" class="order-item">
            <span class="item-name">{{ item.name || `菜品${item.menu_id}` }}</span>
            <span class="item-quantity">x{{ item.quantity }}</span>
          </div>
          <div v-if="order.items.length > 3" class="more-items">
            还有{{ order.items.length - 3 }}个菜品...
          </div>
        </div>

        <div class="order-footer">
          <span class="order-time">{{ formatTime(order.created_at) }}</span>
          <span class="order-amount">¥{{ order.total_amount.toFixed(2) }}</span>
        </div>
      </div>

      <!-- 空状态 -->
      <el-empty v-if="!orderStore.loading && orderStore.orders.length === 0" description="暂无订单">
        <el-button type="primary" @click="goToMenu">去点菜</el-button>
      </el-empty>
    </div>

    <!-- 分页 -->
    <div class="pagination" v-if="orderStore.pagination.total > orderStore.pagination.pageSize">
      <el-pagination
        v-model:current-page="currentPage"
        :page-size="orderStore.pagination.pageSize"
        :total="orderStore.pagination.total"
        layout="prev, pager, next"
        @current-change="handlePageChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useOrderStore } from '../stores/order'

const router = useRouter()
const orderStore = useOrderStore()

const statusFilter = ref('')
const currentPage = ref(1)
const statistics = ref({
  total_orders: 0,
  pending_orders: 0,
  completed_orders: 0,
  total_amount: 0
})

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

// 筛选
const handleFilter = () => {
  orderStore.fetchOrders({ status: statusFilter.value || undefined })
}

// 页码变化
const handlePageChange = (page) => {
  currentPage.value = page
  orderStore.setPage(page)
}

// 查看订单详情
const viewOrder = (id) => {
  router.push(`/orders/${id}`)
}

// 去点菜
const goToMenu = () => {
  router.push('/menu')
}

onMounted(async () => {
  try {
    await Promise.all([
      orderStore.fetchOrders(),
      orderStore.fetchStatistics()
    ])
    statistics.value = orderStore.statistics
  } catch (error) {
    console.error('Failed to load orders:', error)
  }
})
</script>

<style scoped>
.orders-page {
  padding-bottom: 20px;
}

.orders-page h2 {
  font-size: 24px;
  color: #333;
  margin-bottom: 24px;
}

.statistics {
  margin-bottom: 24px;
}

.stat-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.stat-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}

.stat-item:last-child {
  border-bottom: none;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #409eff;
  text-align: right;
  min-width: 80px;
}

.stat-label {
  font-size: 16px;
  color: #333;
  text-align: left;
}

.filter-bar {
  margin-bottom: 16px;
}

.order-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.order-card {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.order-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid #eee;
}

.order-no {
  font-size: 14px;
  color: #666;
}

.order-items {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}

.order-item {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 4px 8px;
  background: #f5f5f5;
  border-radius: 4px;
}

.item-name {
  font-size: 14px;
  color: #333;
}

.item-quantity {
  font-size: 14px;
  color: #666;
}

.more-items {
  font-size: 12px;
  color: #999;
  padding: 4px 8px;
}

.order-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid #eee;
}

.order-time {
  font-size: 12px;
  color: #999;
}

.order-amount {
  font-size: 18px;
  font-weight: bold;
  color: #f56c6c;
}

/* 手机适配 */
@media screen and (max-width: 768px) {
  .orders-page {
    padding: 12px;
    padding-bottom: 80px;
  }

  .orders-page h2 {
    font-size: 18px;
    margin-bottom: 16px;
  }

  .statistics {
    margin-bottom: 16px;
  }

  .stat-grid {
    gap: 12px;
  }

  .stat-item {
    padding: 8px 0;
  }

  .stat-value {
    font-size: 20px;
    min-width: 60px;
  }

  .stat-label {
    font-size: 14px;
  }

  .filter-bar {
    margin-bottom: 12px;
  }

  .order-list {
    gap: 12px;
  }

  .order-card {
    padding: 12px;
  }

  .order-header {
    margin-bottom: 12px;
    padding-bottom: 8px;
  }

  .order-no {
    font-size: 12px;
  }

  .order-items {
    gap: 6px;
    margin-bottom: 12px;
  }

  .order-item {
    padding: 3px 6px;
  }

  .item-name {
    font-size: 12px;
  }

  .item-quantity {
    font-size: 12px;
  }

  .order-footer {
    padding-top: 8px;
  }

  .order-time {
    font-size: 11px;
  }

  .order-amount {
    font-size: 16px;
  }
}

.pagination {
  margin-top: 24px;
  display: flex;
  justify-content: center;
}
</style>
