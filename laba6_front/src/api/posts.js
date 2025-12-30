import api from './client'

export const postApi = {
  getPosts: (search) => api.get('/posts/', { params: { search } }),
  createPost: (data) => api.post('/posts/', data),
  getPost: (slug) => api.get(`/posts/${slug}`),
  updatePost: ({ slug, ...postData }) => api.put(`/posts/${slug}`, postData),
  deletePost: (slug) => api.delete(`/posts/${slug}`),
}
