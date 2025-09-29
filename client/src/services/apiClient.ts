import axios from 'axios';

const baseUrl = import.meta.env.VITE_API_BASE_URL

console.log('API Base URL a ser usada:', baseUrl);
// Configuração base do Axios
const apiClient = axios.create({
  baseURL: baseUrl, // URL do seu backend
  headers: {
    'Content-Type': 'application/json',
  },
});

export default apiClient;
