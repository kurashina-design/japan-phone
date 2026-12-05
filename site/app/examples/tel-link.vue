<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref("03-5253-8111");
const number = computed(() => normalize(input.value));
// Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
const href = computed(() => number.value && `tel:${number.value.international ?? number.value.digits}`);

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ href });
</script>

<template>
  <UFormField
    :label="t('demo.examples.tel-link.label')"
    :help="t('demo.examples.tel-link.help')"
  >
    <UInput
      v-model="input"
      class="w-full"
    />
  </UFormField>
  <p class="mt-4">
    <UButton
      v-if="href && number"
      :to="href"
      icon="i-lucide-phone"
      :label="number.national"
      variant="subtle"
    />
  </p>
</template>
