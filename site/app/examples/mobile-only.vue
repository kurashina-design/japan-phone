<script setup lang="ts">
import { normalize } from "@kurashina-design/moshimoshi";

const input = ref("090-1234-5678");
const number = computed(() => normalize(input.value));
const canReceiveSms = computed(() => number.value?.type === "mobile");

// Site helper: shows these values live next to the demo.
useDemoState({ type: () => number.value?.type ?? null, canReceiveSms });
</script>

<template>
  <UFormField
    label="Mobile number for sign-in"
    help="Try 03-5253-8111 or 050-1234-5678."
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
    :title="canReceiveSms ? `We will send a code to ${number?.national}.` : 'Enter a mobile number (060, 070, 080 or 090).'"
  />
</template>
