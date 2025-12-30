<script setup>
import NavbarLink from './NavbarLink.vue';
</script>

<template>
  <ul class="navbar__center">
    <li class="navbar__center-item">
      <NavbarLink text="Посты" link="/" />
    </li>
    <li class="navbar__center-item">
      <NavbarLink text="Категории" link="/categories" />
    </li>
  </ul>
</template>

<style scoped>
.navbar__center {
  display: flex;
  list-style: none;
  gap: 30px;
  justify-content: center;
}

/* .navbar__list {
  display: flex;
  justify-content: center;
  gap: 30px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.navbar__list-item {
  margin: 0;
} */
</style>
