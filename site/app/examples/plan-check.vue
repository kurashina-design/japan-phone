<script setup lang="ts">
import { isValid } from "@kurashina-design/japan-phone";

const input = ref(["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"].join("\n"));
const rows = computed(() => input.value.split("\n").filter((line) => line.trim())
  .map((line) => ({ line, valid: isValid(line) })));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ invalid: () => rows.value.filter((row) => !row.valid).map((row) => row.line) });
</script>

<template>
  <div class="grid gap-4 sm:grid-cols-2">
    <UFormField :label="t('demo.examples.plan-check.label')">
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
        class="flex items-center gap-2"
      >
        <UBadge
          :label="row.valid ? t('demo.examples.plan-check.valid') : t('demo.examples.plan-check.invalid')"
          :color="row.valid ? 'success' : 'error'"
          variant="subtle"
          size="sm"
          class="w-16 justify-center"
        />
        <code>{{ row.line }}</code>
      </li>
    </ul>
  </div>
</template>
