<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

// A customer list where the same numbers were typed in different ways.
const input = ref(["03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"].join("\n"));

const groups = computed(() => {
  const map = new Map<string, string[]>();
  for (const entry of input.value.split("\n").filter((line) => line.trim())) {
    const key = normalize(entry)?.national ?? entry;
    map.set(key, [...(map.get(key) ?? []), entry]);
  }
  return [...map].map(([number, entries]) => ({ number, entries }));
});

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ groups });
</script>

<template>
  <div class="grid gap-4 sm:grid-cols-2">
    <UFormField :label="t('demo.examples.dedupe.label')">
      <UTextarea
        v-model="input"
        :rows="7"
        class="w-full font-mono"
      />
    </UFormField>
    <ul class="space-y-2 text-sm">
      <li
        v-for="group in groups"
        :key="group.number"
      >
        <code class="font-semibold">{{ group.number }}</code>
        <UBadge
          :label="`${group.entries.length}`"
          variant="subtle"
          size="sm"
          class="ms-2"
        />
      </li>
    </ul>
  </div>
</template>
