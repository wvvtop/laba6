<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation class="category__edit_back" text="Назад" page="/categories" />
    </template>

    <template #page__content_item>
      <div class="category__edit">
        <CategoryForm v-model="name" @submit="handleSubmit">
          <template #title>
            <h1>Редактирование категории: {{ category?.name }}</h1>
          </template>
          <template #button>
            <ButtonComponent text="Изменить" />
          </template>
        </CategoryForm>
      </div>
    </template>
  </PageLayout>

</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { ref, } from 'vue'
import ButtonComponent from '@/components/ButtonComponent.vue'
import CategoryForm from './CategoryForm.vue'
import { useCategory, useUpdateCategory } from '@/composables/useCategories'
import ButtonNavigation from '@/components/ButtonNavigation.vue'
import PageLayout from '@/layouts/PageLayout.vue'


const route = useRoute()
const router = useRouter()
const id = route.params.id

const { data: category } = useCategory(id)
const name = ref('')
console.log(id)

const { mutateAsync: updateCategory } = useUpdateCategory()

const handleSubmit = async () => {
  if (!name.value.trim()) {
    alert('Название не может быть пустым')
    return
  }
  try {
    await updateCategory({ id: id, name: name.value })
    router.push('/categories')
  } catch (err) {
    alert(err.response?.data?.detail || "Ошибка при обновлении")
  }
}

</script>

<style>
.category__edit {
  display: flex;
  flex-direction: column;
  align-items: center;
}
</style>
