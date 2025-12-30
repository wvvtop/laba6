<script setup lang="ts">
import NavbarCenterLinks from '@/components/NavbarCenterLinks.vue';

</script>

<template>
  <div class="page">
    <nav class="page__navbar">
      <div class="page__navbar_left">
        <slot class="page__navbar_left-item" name="page__navbar_left"></slot>
      </div>
      <div class="page__navbar_center">
        <NavbarCenterLinks class="page__navbar_center-item" />
      </div>

      <div class="page__navbar_right">
        <slot class="page__navbar_right-item" name="page__navbar_right"></slot>
      </div>

    </nav>

    <main class="page__content">
      <slot name="page__content_item"></slot>
    </main>
  </div>
</template>

<style scoped>
.page__navbar {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  background-color: #2c3e50;
  padding: 15px;
  border-radius: 0 0 8px 8px;
  margin-bottom: 20px;
}

.page__navbar_left {
  /* grid-column: 1; */
}

.page__navbar_center {
  /* grid-column: 2; */
}

.page__navbar_right {
  display: flex;
  justify-content: flex-end;
}
</style>
