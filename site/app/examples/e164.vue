<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref("090-1234-5678");
const number = computed(() => normalize(input.value));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ international: () => number.value?.international ?? null });
</script>

<template>
  <UFormField
    :label="t('demo.examples.e164.label')"
    :help="t('demo.examples.e164.help')"
  >
    <UInput
      v-model="input"
      class="w-full"
    />
  </UFormField>
  <p class="mt-4 font-mono text-lg">
    {{ number ? number.international ?? t('demo.examples.e164.domestic') : "—" }}
  </p>
</template>
