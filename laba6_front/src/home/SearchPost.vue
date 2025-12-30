<template>
  <InputText v-model="localValue" placeholder="Введите поиск" />
</template>

<script setup>
import { ref, watch } from 'vue'
import { useDebounceFn } from '@vueuse/core'
import InputText from '@/components/InputText.vue'

const props = defineProps({
  modelValue: String
})
const emit = defineEmits(['update:modelValue'])

const localValue = ref(props.modelValue ?? '')


const debounced = useDebounceFn((val) => {
  emit('update:modelValue', val.trim())
}, 500)


watch(localValue, (val) => {
  debounced(val)
})
</script>
