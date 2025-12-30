<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation page="/" text="На главную" class="home_page__edit_post" />
    </template>

    <template #page__content_item>
      <div class="post_edit">
        {{ post?.name }}
        <PostForm v-model="postData" @submit="handleSubmit">
          <template #title>
            <h1>Изменение поста!</h1>
          </template>
          <template #button>
            <ButtonComponent text="Изменить" />
          </template>
        </PostForm>
      </div>
    </template>
  </PageLayout>

</template>

<script setup>
import ButtonNavigation from '@/components/ButtonNavigation.vue';
import { usePost, useUpdatePost } from '@/composables/usePosts';
import { useRoute } from 'vue-router';
import PostForm from './PostForm.vue';
import { reactive, watch } from 'vue';
import ButtonComponent from '@/components/ButtonComponent.vue';
import router from '@/router';
import PageLayout from '@/layouts/PageLayout.vue';

const route = useRoute()
const slug = route.params.slug

const { data: getPost } = usePost(slug)

const postData = reactive({
  name: "",
  content: "",
  image_url: "",
  category_id: 1,
  slug: slug,
})

watch(() => getPost.value, (newPost) => {
  if (newPost) {
    postData.name = newPost.name || ""
    postData.content = newPost.content || ""
    postData.image_url = newPost.image_url || ""
    postData.category_id = newPost.category_id || 1
  }
}, { immediate: true })

const { mutateAsync: postEdit } = useUpdatePost(slug)

const handleSubmit = async () => {
  try {
    await postEdit(postData)
    router.push("/")
  } catch (err) {
    console.log(err)
    alert(err.response?.data?.detail || "Ошибка при изменении")
  }
}
</script>

<style scoped></style>
