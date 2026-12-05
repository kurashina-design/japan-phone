<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref(`id,phone
1,03(5253)8111
2,090 1234 5678
3,03-1234-5678
4,TEL:092-513-5612`);

// Rows that cannot be cleaned keep their value and are flagged.
const output = computed(() => {
  const [, ...rows] = input.value.trim().split("\n");
  const lines = rows.map((row) => {
    const [id, phone = ""] = row.split(",");
    const number = normalize(phone);
    return [id, number ? number.national : phone, number ? "ok" : "check"].join(",");
  });
  return ["id,phone,status", ...lines].join("\n");
});

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ check: () => output.value.split("\n").filter((line) => line.endsWith(",check")).length });
</script>

<template>
  <div class="grid gap-4 sm:grid-cols-2">
    <UFormField :label="t('demo.examples.csv-cleanup.in')">
      <UTextarea
        v-model="input"
        :rows="6"
        class="w-full font-mono"
      />
    </UFormField>
    <UFormField :label="t('demo.examples.csv-cleanup.out')">
      <pre class="rounded-md bg-elevated p-3 text-sm">{{ output }}</pre>
    </UFormField>
  </div>
</template>
