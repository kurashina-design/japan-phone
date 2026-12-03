<script setup lang="ts">
import { normalize } from "@kurashina-design/moshimoshi";

const input = ref("090-1234-5678");
const number = computed(() => normalize(input.value));

// Site helper: shows these values live next to the demo.
useDemoState({ international: () => number.value?.international ?? null });
</script>

<template>
  <UFormField
    label="Phone number"
    help="Try 0120-123-456: toll-free numbers have no international form."
  >
    <UInput
      v-model="input"
      class="w-full"
    />
  </UFormField>
  <p class="mt-4 font-mono text-lg">
    {{ number ? number.international ?? "(domestic only)" : "—" }}
  </p>
</template>
