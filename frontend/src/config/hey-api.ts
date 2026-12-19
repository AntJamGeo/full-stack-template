import type { CreateClientConfig } from "@/client/client.gen";
import { settings } from "@/config/root";

export const createClientConfig: CreateClientConfig = (config) => ({
  ...config,
  baseUrl: settings.apiBaseUrl,
});
