<script setup lang="ts">
import { normalize } from "@kurashina-design/moshimoshi";

// Lines copied from web pages and email signatures.
const input = ref([
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
  "FAX:03-5253-8112",
].join("\n"));

const rows = computed(() => input.value.split("\n").filter((line) => line.trim())
  .map((line) => ({ line, national: normalize(line)?.national ?? null })));

// Site helper: shows these values live next to the demo.
useDemoState({ rows });
</script>

<template>
  <UFormField label="One pasted line per row">
    <UTextarea
      v-model="input"
      :rows="5"
      class="w-full"
    />
  </UFormField>
  <ul class="mt-4 space-y-1 text-sm">
    <li
      v-for="(row, index) in rows"
      :key="index"
      class="flex items-center gap-2"
    >
      <UIcon
        :name="row.national ? 'i-lucide-check' : 'i-lucide-x'"
        :class="row.national ? 'text-success' : 'text-error'"
      />
      <code>{{ row.national ?? "not a single number" }}</code>
    </li>
  </ul>
</template>
