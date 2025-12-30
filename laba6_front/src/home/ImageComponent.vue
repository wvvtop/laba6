<template>
  <div class="post-image">
    <img class="post-image__item" :src="src" alt="картинка поста" />
  </div>
</template>

<script setup>
defineProps({
  src: String
})
</script>

<style scoped>
.post-image {
  padding: 10px;
}

.post-image__item {
  border-radius: 10px;
  max-width: 400px;
  max-height: 400px;
}
</style>
