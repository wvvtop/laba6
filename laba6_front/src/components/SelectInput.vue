<template>
  <select class="select_input" name="" id="" :value="modelValue" @change="handleChange">
    <option value="" disabled>Выберите категорию</option>
    <option v-for="val in values" :value="val.id" :key="val.id">{{ val.name }}</option>
  </select>
</template>

<script setup>

defineProps({
  values: Array,
  modelValue: Number
})


const emit = defineEmits(['update:modelValue'])

const handleChange = (event) => {
  const value = event.target.value
  emit('update:modelValue', value)
}
</script>

<style scoped>
.select_input {
  padding: 12px 16px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 16px;
  width: 100%;
  box-sizing: border-box;
  transition: border-color 0.3s;
}

.select_input:focus {
  outline: none;
  border-color: #3498db;
  box-shadow: 0 0 0 2px rgba(52, 152, 219, 0.2);
}
</style>
