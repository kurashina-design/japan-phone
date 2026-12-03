<script setup lang="ts">
import { normalize } from "@kurashina-design/moshimoshi";

const input = ref("０３（５２５３）８１１１");
const number = computed(() => normalize(input.value));

// Site helper: shows these values live next to the demo.
useDemoState({ number });
</script>

<template>
  <UFormField
    label="Phone number"
    help="Try 090--1234-5678 or 03-1234-5678."
    :error="input && !number ? 'Enter a phone number that exists in Japan.' : false"
  >
    <UInput
      v-model="input"
      class="w-full"
      inputmode="tel"
    />
  </UFormField>
  <p
    v-if="number"
    class="mt-3 text-sm"
  >
    Saved as <code>{{ number.national }}</code>
  </p>
</template>
