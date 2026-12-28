import { defineConfig } from "cf/config";

export default defineConfig({
  worker: {
    name: "connoisseurship",
    compatibilityDate: "2026-12-28",
    workersDev: true,
    previewUrls: false,
  },
});
