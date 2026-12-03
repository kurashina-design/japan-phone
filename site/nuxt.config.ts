import { fileURLToPath } from "node:url";

const baseURL = process.env.NUXT_APP_BASE_URL || "/";

export default defineNuxtConfig({
  compatibilityDate: "2026-11-01",
  modules: ["@nuxt/ui", "@nuxt/content", "@nuxtjs/i18n"],
  css: ["~/assets/css/main.css"],
  devtools: { enabled: false },

  // A fixed port in this project's band (4900-4999) avoids clashes with other local projects.
  devServer: { port: 4900 },

  // The site imports the library source, so every demo runs on the table bundled in this repository.
  // moshimoshi.ts gives nodejs/core.js the same numbers.tsv that the Node.js package reads.
  alias: {
    "@kurashina-design/moshimoshi": fileURLToPath(new URL("./moshimoshi.ts", import.meta.url)),
  },

  app: {
    head: {
      link: [{ rel: "icon", type: "image/svg+xml", href: `${baseURL}favicon.svg` }],
    },
  },

  ui: {
    fonts: false,
  },

  icon: {
    serverBundle: { collections: ["lucide", "simple-icons"] },
    clientBundle: { scan: true },
  },

  content: {
    experimental: { sqliteConnector: "native" },
    build: {
      markdown: {
        highlight: {
          theme: { default: "github-light", dark: "github-dark" },
          langs: ["vue", "ts", "js", "python", "java", "xml", "json", "bash"],
        },
      },
    },
  },

  // Runtime highlighting for the example sources rendered with <MDC>.
  mdc: {
    highlight: {
      // MDC highlights through this route. During `nuxt generate` the result is stored in the page payload.
      noApiRoute: false,
      theme: { default: "github-light", dark: "github-dark" },
      langs: ["vue", "ts", "js", "python", "java", "xml", "json", "bash"],
    },
  },

  i18n: {
    baseUrl: process.env.SITE_ORIGIN || "https://moshimoshi.kurashina.jp",
    defaultLocale: "en",
    strategy: "prefix_except_default",
    detectBrowserLanguage: false,
    locales: [
      { code: "en", language: "en", name: "English", file: "en.json" },
      { code: "ja", language: "ja", name: "日本語", file: "ja.json" },
    ],
  },

  nitro: {
    prerender: {
      crawlLinks: true,
      routes: ["/", "/ja"],
      failOnError: true,
    },
  },
});
