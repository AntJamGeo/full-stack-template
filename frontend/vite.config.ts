import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  resolve: { tsconfigPaths: true },
  server: {
    host: process.env.APP__HOST || "0.0.0.0",
    port: Number(process.env.APP__PORT || 5173),
    strictPort: true,
  },
});
