<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation page="/" text="На главную" class="home_page__create_post" />
    </template>

    <template #page__content_item>
      <div class="post_create">

        <PostForm v-model="postData" @submit="handleSubmit">
          <template #title>
            <h1>Создание поста!</h1>
          </template>
          <template #button>
            <ButtonComponent text="Создать" />
          </template>
        </PostForm>
      </div>
    </template>
  </PageLayout>
</template>

<script setup>
import { reactive } from 'vue';
import PostForm from './PostForm.vue';
import ButtonComponent from '@/components/ButtonComponent.vue';
import { useCreatePost } from '@/composables/usePosts';
import router from '@/router';
import ButtonNavigation from '@/components/ButtonNavigation.vue';
import PageLayout from '@/layouts/PageLayout.vue';

const postData = reactive({
  name: "",
  content: "",
  image_url: "",
  category_id: 1
})

const { mutateAsync: createPost } = useCreatePost()

const handleSubmit = async () => {
  try {
    await createPost(postData)
    router.push("/")
  } catch (err) {
    alert(err.response?.data?.detail || "Ошибка при создании")
  }
}
</script>

<style scoped>
.post_create {
  display: flex;
  flex-direction: column;
  align-items: center;
}
</style>
