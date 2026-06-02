<template>
  <div id="app">
    <el-container>
      <el-header>
        <div class="header-content">
          <h1 @click="goHome">🏠 家庭点菜</h1>
          <div class="header-right">
            <el-badge :value="cartStore.totalItems" :hidden="cartStore.totalItems === 0">
              <el-button @click="goToCart" circle>
                <el-icon><ShoppingCart /></el-icon>
              </el-button>
            </el-badge>
          </div>
        </div>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
      <el-footer>
        <div class="footer-nav">
          <div class="nav-item" :class="{ active: currentRoute === '/' }" @click="goToMenu">
            <el-icon><Menu /></el-icon>
            <span>菜单</span>
          </div>
          <div class="nav-item" :class="{ active: currentRoute === '/cart' }" @click="goToCart">
            <el-badge :value="cartStore.totalItems" :hidden="cartStore.totalItems === 0">
              <el-icon><ShoppingCart /></el-icon>
            </el-badge>
            <span>购物车</span>
          </div>
          <div class="nav-item" :class="{ active: currentRoute === '/orders' }" @click="goToOrders">
            <el-icon><List /></el-icon>
            <span>订单</span>
          </div>
        </div>
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useCartStore } from './stores/cart'
import { Menu, ShoppingCart, List } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const cartStore = useCartStore()

const currentRoute = computed(() => route.path)

const goToMenu = () => router.push('/')
const goToCart = () => router.push('/cart')
const goToOrders = () => router.push('/orders')
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Microsoft YaHei', sans-serif;
  background-color: #f5f5f5;
}

.el-header {
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  height: 50px !important;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 50px;
  padding: 0 16px;
}

.header-content h1 {
  font-size: 18px;
  color: #333;
  cursor: pointer;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.el-main {
  min-height: calc(100vh - 110px);
  max-width: 100%;
  margin: 0;
  padding: 0;
  margin-top: 50px;
}

.el-footer {
  background-color: #fff;
  box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.1);
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: 100;
}

.footer-nav {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-around;
  align-items: center;
  height: 60px;
}

.nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  cursor: pointer;
  color: #666;
  transition: color 0.3s;
}

.nav-item:hover,
.nav-item.active {
  color: #409eff;
}

.nav-item .el-icon {
  font-size: 20px;
  margin-bottom: 4px;
}

.nav-item span {
  font-size: 12px;
}
</style>
