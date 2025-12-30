<template>
  <div class="posts">
    <PostComponent v-for="post in posts" :post="post" :key="post.slug" />
  </div>
</template>

<script setup>
import { usePosts } from '@/composables/usePosts';
import PostComponent from './PostComponent.vue';
import { toRef } from 'vue';

const props = defineProps({
  search: String
})

const searchRef = toRef(props, 'search')

const { data: posts, isLoading } = usePosts(searchRef)

</script>

<style scoped>
.posts {
  display: flex;
  flex-direction: column;
  gap: 20px;
}
</style>
