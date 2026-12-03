<script setup lang="ts">
import { normalize } from "@kurashina-design/moshimoshi";

// Digits as stored in a database column.
const stored = ref("0499823111");
const number = computed(() => normalize(stored.value));

// Site helper: shows these values live next to the demo.
useDemoState({ national: () => number.value?.national ?? null });
</script>

<template>
  <UFormField
    label="Stored digits"
    help="Try 0352538111, 0942210000 or 0570123456."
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
