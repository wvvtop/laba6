import { postApi } from '@/api/posts'
import { useMutation, useQuery, useQueryClient } from '@tanstack/vue-query'
import { computed, isRef } from 'vue'

export function usePosts(search) {
  const searchValue = computed(() => (isRef(search) ? search.value : search))

  return useQuery({
    queryKey: ['posts', searchValue],
    queryFn: () => postApi.getPosts(searchValue.value).then((res) => res.data),
    staleTime: 1000 * 60,
  })
}

export function useCreatePost() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data) => postApi.createPost(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] })
    },
    onError: (error) => {
      console.error(error)
    },
  })
}

export function useUpdatePost() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (data) => postApi.updatePost(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] })
    },
    onError: (error) => {
      console.error(error)
    },
  })
}

export function usePost(slug) {
  return useQuery({
    queryKey: ['post', slug],
    queryFn: () => postApi.getPost(slug).then((res) => res.data),
    enabled: !!slug,
  })
}

export function useDeletePost() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: (slug) => postApi.deletePost(slug),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['posts'] })
    },
    onError: (error) => {
      // Обработка ошибок (требуется в задании)
      console.error('Ошибка удаления поста:', error)
      // Можно показать уведомление пользователю
    },
  })
}
