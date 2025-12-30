<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation class="category_page__create" page="/categories/create" text="Создать новую категорию" />
    </template>

    <template #page__content_item>
      <div class="category_page">
        <CategoryTable />
      </div>
    </template>
  </PageLayout>
</template>

<script setup>


import ButtonNavigation from '@/components/ButtonNavigation.vue';
import CategoryTable from './CategoryTable.vue';
import PageLayout from '@/layouts/PageLayout.vue';


</script>

<style scoped>
.category_page {
  display: flex;
  flex-direction: column;
  align-items: center;
}
</style>
