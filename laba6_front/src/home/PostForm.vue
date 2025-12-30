<template>
  <form class="post_form" @submit.prevent="handleSubmit">
    <slot name="title"></slot>
    <div class="post_form__fields">
      <input-text placeholder="Введите заголовк" v-model="modelValueLoc.name" />
      <text-area v-model="modelValueLoc.content" placeholder="Введите текст" />
      <input-text placeholder="Введите ссылку на изображение" v-model="modelValueLoc.image_url" />
      <select-input :values="categories" v-model="modelValueLoc.category_id" />
    </div>

    <div class="post_form__button">
      <slot name="button"></slot>
    </div>
  </form>
</template>

<script setup>
import InputText from '@/components/InputText.vue';
import SelectInput from '@/components/SelectInput.vue';
import TextArea from '@/components/TextArea.vue';
import { useCategories } from '@/composables/useCategories';
import { computed } from 'vue';

const emit = defineEmits(["update:modelValue", "submit"])

const props = defineProps({
  modelValue: Object
})

const { data: categories } = useCategories()

const modelValueLoc = computed({
  get: () => props.modelValue,
  set: (value) => emit("update:modelValue", value)
})

const handleSubmit = () => {
  emit("submit")
}
</script>

<style scoped>
.post_form {
  border: 1px solid black;
  padding: 20px;
  border-radius: 10px;
  width: 700px;
  margin: 0 auto;
}

.post_form__fields {
  display: flex;
  flex-direction: column;
  gap: 15px;
  margin: 20px 0;
}

.post_form__button {
  display: flex;
  justify-content: center;
}
</style>
