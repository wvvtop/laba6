<template>
  <router-link class="button_nav" :to="page">
    {{ text }}
  </router-link>
</template>

<script setup>
defineProps({
  page: String,
  text: String
})
</script>

<style scoped>
.button_nav {
  color: white;
  text-decoration: none;
  font-size: 16px;
  font-weight: 500;
  padding: 10px 20px;
  border-radius: 6px;
  transition: all 0.3s ease;
  display: inline-block;
  background-color: #3498db;
}

.button_nav:hover {
  background-color: rgba(255, 255, 255, 0.1);
  transform: translateY(-2px);
}
</style>
