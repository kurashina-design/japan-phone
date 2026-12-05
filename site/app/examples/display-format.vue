<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

// Digits as stored in a database column.
const stored = ref("0499823111");
const number = computed(() => normalize(stored.value));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ national: () => number.value?.national ?? null });
</script>

<template>
  <UFormField
    :label="t('demo.examples.display-format.label')"
    :help="t('demo.examples.display-format.help')"
  >
    <UInput
      v-model="stored"
      class="w-full font-mono"
    />
  </UFormField>
  <p class="mt-4 text-2xl font-semibold tabular-nums">
    {{ number?.national ?? "—" }}
  </p>
</template>
