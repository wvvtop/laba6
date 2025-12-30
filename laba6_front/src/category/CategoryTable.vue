<template>
  <table class="category_page__table">
    <thead>
      <tr>
        <th class="category_page__table-header">id</th>
        <th class="category_page__table-header">name</th>
        <th class="category_page__table-header delete">delete this</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="category in categories" :key="category.id">
        <td class="category_page__table-content">
          {{ category.id }}
        </td>
        <td class="category_page__table-content">
          <router-link :to="`/categories/edit/${category.id}`" class="category-link">
            {{ category.name }}
          </router-link>
        </td>
        <td class="category_page__table-content">
          <ButtonComponent text="Удалить" @action="handleDeleteCategory(category.id)" />
        </td>
      </tr>
    </tbody>
  </table>
</template>

<script setup>
import ButtonComponent from '@/components/ButtonComponent.vue';
import { useCategories, useDeleteCategory } from '@/composables/useCategories';

const { data: categories, isLoading } = useCategories()

const { mutateAsync: deleteCategory, } = useDeleteCategory()

const handleDeleteCategory = async (id) => {
  if (confirm("Вы уверены что хотите удалить?")) {
    try {
      await deleteCategory(id)
    } catch (err) {
      alert(err.response?.data?.detail || "Ошибка удаления")
    }
  }
}

</script>

<style scoped>
.category_page__table {
  border-collapse: collapse;
  /* Убирает двойные линии */
  border: 2px solid #333;
  font-family: Arial, sans-serif;
}

.category_page__table-header,
.category_page__table-content {
  border: 1px solid #666;
  padding: 8px 12px;
  text-align: left;
}

.category_page__table-header.delete {
  color: red;
}
</style>
