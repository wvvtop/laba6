import CategoryCreate from '@/category/CategoryCreate.vue'
import CategoryEdit from '@/category/CategoryEdit.vue'
import CategoryPage from '@/category/CategoryPage.vue'
import CreatePost from '@/home/CreatePost.vue'
import HomePage from '@/home/HomePage.vue'
import PostEdit from '@/home/PostEdit.vue'
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: HomePage,
  },
  {
    path: '/categories',
    name: 'categories',
    component: CategoryPage,
  },
  {
    path: '/categories/create',
    name: 'category create',
    component: CategoryCreate,
  },
  {
    path: '/categories/edit/:id',
    name: 'category edit',
    component: CategoryEdit,
    props: true,
  },
  {
    path: '/create',
    name: 'post create',
    component: CreatePost,
  },
  {
    path: '/:slug',
    name: 'post edit',
    component: PostEdit,
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
})

export default router
