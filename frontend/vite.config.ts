import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/auth': 'http://localhost:8000',
      '/predictions': 'http://localhost:8000',
      '/healthz': 'http://localhost:8000',
    },
  },
})
