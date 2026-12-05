<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref([
  "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
  "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
].join("\n"));

const counts = computed(() => {
  const result: Record<string, number> = {};
  for (const line of input.value.split("\n").filter((value) => value.trim())) {
    const type = normalize(line)?.type ?? "invalid";
    result[type] = (result[type] ?? 0) + 1;
  }
  return result;
});
const largest = computed(() => Math.max(1, ...Object.values(counts.value)));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ counts });
</script>

<template>
  <div class="grid gap-4 sm:grid-cols-2">
    <UFormField :label="t('demo.examples.type-stats.label')">
      <UTextarea
        v-model="input"
        :rows="9"
        class="w-full font-mono"
      />
    </UFormField>
    <ul class="space-y-2 text-sm">
      <li
        v-for="type in Object.keys(counts).sort()"
        :key="type"
      >
        <div class="flex justify-between">
          <code>{{ type }}</code><span class="tabular-nums">{{ counts[type] }}</span>
        </div>
        <UProgress
          :model-value="counts[type]"
          :max="largest"
          :color="type === 'invalid' ? 'error' : 'primary'"
          size="sm"
        />
      </li>
    </ul>
  </div>
</template>
