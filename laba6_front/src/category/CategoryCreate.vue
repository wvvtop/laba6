<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation class="category__create_back" text="Назад" page="/categories" />
    </template>

    <template #page__content_item>
      <div class="category__create">
        <CategoryForm v-model="name" @submit="handleSubmit">
          <template #title>
            <h1>Создание категории!</h1>
          </template>
          <template #button>
            <ButtonComponent text="Создать" />
          </template>
        </CategoryForm>
      </div>
    </template>
  </PageLayout>
</template>

<script setup>
import ButtonComponent from '@/components/ButtonComponent.vue';
import CategoryForm from './CategoryForm.vue';
import { ref } from 'vue';
import { useCreateCategory } from '@/composables/useCategories';
import ButtonNavigation from '@/components/ButtonNavigation.vue';
import { useRouter } from 'vue-router';
import PageLayout from '@/layouts/PageLayout.vue';

const router = useRouter()
const name = ref('')

const { mutateAsync: createCategory } = useCreateCategory()

const handleSubmit = async () => {
  try {
    await createCategory({ name: name.value })
    router.push('/categories')
  } catch (err) {
    alert(err.response?.data?.detail || "Ошибка при создании")
  }
}
</script>

<style scoped>
.category__create {
  display: flex;
  flex-direction: column;
  align-items: center;
}
</style>
