<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref(["+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"].join("\n"));
const rows = computed(() => input.value.split("\n").filter((line) => line.trim())
  .map((line) => ({ line, number: normalize(line) })));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ rows: () => rows.value.map((row) => row.number?.national ?? null) });
</script>

<template>
  <div class="grid gap-4 sm:grid-cols-2">
    <UFormField :label="t('demo.examples.international-input.label')">
      <UTextarea
        v-model="input"
        :rows="6"
        class="w-full font-mono"
      />
    </UFormField>
    <ul class="space-y-1 text-sm">
      <li
        v-for="(row, index) in rows"
        :key="index"
      >
        <code v-if="row.number">{{ row.number.national }}</code>
        <span
          v-else
          class="text-error"
        >{{ t('demo.examples.international-input.rejected') }}</span>
      </li>
    </ul>
  </div>
</template>
