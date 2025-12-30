<template>
  <div class="post">
    <h1 class="post__title">
      <router-link :to="post.slug">
        {{ post.name }}
      </router-link>
      <ButtonComponent text="Удалить" @action="handleDeletePost" />
    </h1>
    <p class="post__content">
      {{ post.content }}
    </p>
    <ImageComponent class="post__img" :src="post.image_url" />
  </div>

</template>

<script setup>
import ButtonComponent from '@/components/ButtonComponent.vue';
import ImageComponent from './ImageComponent.vue';
import { useDeletePost } from '@/composables/usePosts';

const props = defineProps({
  post: Object
})

const { mutateAsync: deletePost } = useDeletePost()

const handleDeletePost = async () => {
  if (confirm("Вы уверены что хотите удалить?")) {
    try {
      await deletePost(props.post.slug)
    } catch (err) {
      alert(err.response?.data?.detail || "Ошибка удаления")
    }
  }
}
</script>

<style scoped>
.post {
  border: 1px solid #000;
  border-radius: 10px;
  width: 700px;
  padding: 10px;
  margin: 0 auto;
}

.post__title {
  /* margin: 0px; */
  font-size: 32px;
}

.post__content {
  margin: 0px;
  font-size: 24px;
}

.post__title {
  display: flex;
  justify-content: space-between;
}
</style>
