<script setup lang="ts">
import { extract } from "@kurashina-design/japan-phone";

// The contact section of a company page. The same number appears twice in different notations.
const page = ref(`本社 TEL 03-5253-8111 / FAX 03-5253-8112
From overseas: +81-3-5253-8111
福岡支店 TEL 092-513-5612`);

const found = computed(() => extract(page.value));
const unique = computed(() => [...new Map(found.value.map((number) => [number.digits, number])).values()]);

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ found: () => found.value.length, unique: () => unique.value.map((number) => number.national) });
</script>

<template>
  <UFormField :label="t('demo.examples.company-page.label')">
    <UTextarea
      v-model="page"
      :rows="4"
      class="w-full"
    />
  </UFormField>
  <ul class="mt-4 space-y-1 text-sm">
    <li
      v-for="number in unique"
      :key="number.digits"
    >
      <code>{{ number.national }}</code>
    </li>
  </ul>
</template>
