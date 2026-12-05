<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref("090-1234-5678");
const number = computed(() => normalize(input.value));
const canReceiveSms = computed(() => number.value?.type === "mobile");

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ type: () => number.value?.type ?? null, canReceiveSms });
</script>

<template>
  <UFormField
    :label="t('demo.examples.mobile-only.label')"
    :help="t('demo.examples.mobile-only.help')"
  >
    <UInput
      v-model="input"
      class="w-full"
      inputmode="tel"
    />
  </UFormField>
  <UAlert
    class="mt-4"
    :color="canReceiveSms ? 'success' : 'warning'"
    variant="subtle"
    :icon="canReceiveSms ? 'i-lucide-message-square' : 'i-lucide-phone-off'"
    :title="canReceiveSms ? t('demo.examples.mobile-only.send', { number: number?.national }) : t('demo.examples.mobile-only.needMobile')"
  />
</template>
