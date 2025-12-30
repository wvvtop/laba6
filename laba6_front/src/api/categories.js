import api from './client'

export const categoryApi = {
  getCategories: () => api.get('/categories'),
  deleteCategories: (id) => api.delete(`/categories/${id}`),
  createCategory: (data) => api.post('/categories/', data),
  getCategory: (id) => api.get(`/categories/${id}`),
  updateCategory: ({ id, ...categoryData }) => api.put(`/categories/${id}`, categoryData),
}
