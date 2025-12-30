import { categoryApi } from '@/api/categories'
import { useMutation, useQuery, useQueryClient } from '@tanstack/vue-query'

export function useCategories() {
  return useQuery({
    queryKey: ['categories'],
    queryFn: () => categoryApi.getCategories().then((res) => res.data),
    staleTime: 1000 * 60,
  })
}

export function useCategory(id) {
  return useQuery({
    queryKey: ['category', id],
    queryFn: () => categoryApi.getCategory(id).then((res) => res.data),
    enabled: !!id, // Запрос выполнится только если есть id
  })
}

export function useDeleteCategory() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (id) => categoryApi.deleteCategories(id),
    onSuccess: () => {
      // Инвалидируем кэш категорий после удаления
      queryClient.invalidateQueries({ queryKey: ['categories'] })
      // Также инвалидируем посты, т.к. они могут ссылаться на категории
      queryClient.invalidateQueries({ queryKey: ['posts'] })
    },
    onError: (error) => {
      // Обработка ошибок (требуется в задании)
      console.error('Ошибка удаления категории:', error)
      // Можно показать уведомление пользователю
    },
  })
}

export function useCreateCategory() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data) => categoryApi.createCategory(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['categories'] })
    },
    onError: (error) => {
      console.error(error)
    },
  })
}

export function useUpdateCategory() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data) => categoryApi.updateCategory(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['categories'] })
    },
    onError: (error) => {
      console.error(error)
    },
  })
}
