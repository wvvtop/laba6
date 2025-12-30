<template>
  <form class="category_form" @submit.prevent="handleSubmit">
    <slot class="category_form__title" name="title"></slot>
    <div class="category_form__fields">
      <input-text placeholder="Введите название" v-model="modelValueLoc" />
    </div>
    <div class="category_form__button">
      <slot class="category_form__button" name="button"></slot>
    </div>

  </form>

</template>

<script setup>
import InputText from '@/components/InputText.vue';
import { computed } from 'vue';

const emit = defineEmits(['update:modelValue', 'submit'])

const props = defineProps({
  modelValue: String
})

const modelValueLoc = computed({
  get: () => props.modelValue,
  set: (value) => emit("update:modelValue", value)
})

const handleSubmit = () => emit('submit')
</script>

<style scoped>
.category_form {
  border: 1px solid black;
  padding: 20px;
  border-radius: 10px;
  max-width: 500px;
  margin: 0 auto;
}

.category_form__fields {
  display: flex;
  flex-direction: column;
  gap: 15px;
  margin: 20px 0;
}

.category_form__input {
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 16px;
  width: 100%;
  box-sizing: border-box;
  transition: border-color 0.3s;
}

.category_form__input:focus {
  outline: none;
  border-color: #3498db;
  box-shadow: 0 0 0 2px rgba(52, 152, 219, 0.2);
}

.category_form__input::placeholder {
  color: #999;
}

.category_form__button {
  display: flex;
  justify-content: center;
}
</style>
