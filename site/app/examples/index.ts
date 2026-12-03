import type { Component } from 'vue'

// Each example's interactive demo is one SFC in this folder. The demo is site UI only; the page shows
// the library code in Node.js, Python, and Java (site/snippets/, checked by scripts/site_snippets.py).
const demos = import.meta.glob<{ default: Component }>('./*.vue')

export function hasExample(name: string) {
  return `./${name}.vue` in demos
}

export function loadExample(name: string) {
  const load = demos[`./${name}.vue`]
  if (!load)
    throw new Error(`Unknown example: ${name}`)
  return defineAsyncComponent(load)
}

