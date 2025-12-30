<template>
  <router-link :to="link" class="navbar__link" active-class="navbar__link--active">
    {{ text }}
  </router-link>
</template>

<script setup>
defineProps({
  link: String,
  text: String
})
</script>

<style scoped>
.navbar__link {
  color: white;
  text-decoration: none;
  font-size: 16px;
  font-weight: 500;
  padding: 10px 20px;
  border-radius: 6px;
  transition: all 0.3s ease;
  display: inline-block;
}

.navbar__link:hover {
  background-color: rgba(255, 255, 255, 0.1);
  transform: translateY(-2px);
}

.navbar__link--active {
  background-color: #3498db;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

.navbar__link--active:hover {
  background-color: #2980b9;
}
</style>
