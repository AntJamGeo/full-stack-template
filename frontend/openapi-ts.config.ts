import { defineConfig } from "@hey-api/openapi-ts";

const apiUrl = process.env.APP__API_URL || "http://localhost:8000";

export default defineConfig({
  input: `${apiUrl}/openapi.json`,
  output: {
    path: "src/client",
    postProcess: ["oxfmt"],
  },
  plugins: [
    {
      name: "@hey-api/typescript",
      enums: "javascript",
    },
    {
      name: "@hey-api/sdk",
      responseStyle: "data",
    },
    {
      name: "@hey-api/client-fetch",
      runtimeConfigPath: "./src/config/hey-api.ts",
    },
  ],
});
