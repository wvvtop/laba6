<template>
  <PageLayout>
    <template #page__navbar_right>
      <ButtonNavigation page="/create/" text="Создать пост" class="home_page__create_post" />
    </template>
    <template #page__content_item>
      <div class="home_page">
        <h1>Главная страница</h1>

        <SearchPost v-model="search" />
        <BasePosts :search="search" />
      </div>
    </template>
  </PageLayout>

</template>


<script setup>
import ButtonNavigation from '@/components/ButtonNavigation.vue';
import BasePosts from './BasePosts.vue';
import SearchPost from './SearchPost.vue';
import { ref } from 'vue';
import PageLayout from '@/layouts/PageLayout.vue';

const search = ref('')
</script>

<style scoped>
.home_page {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 25px;
}
</style>
