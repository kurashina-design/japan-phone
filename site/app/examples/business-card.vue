<script setup lang="ts">
import { extract } from "@kurashina-design/japan-phone";

// Text read from a business card printed in vertical writing, with kanji digits.
const card = ref(`株式会社サンプル 営業部
電話 〇三（五二五三）八一一一
携帯 〇九〇－一二三四－五六七八`);
const found = computed(() => extract(card.value));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ found });
</script>

<template>
  <UFormField :label="t('demo.examples.business-card.label')">
    <UTextarea
      v-model="card"
      :rows="4"
      class="w-full"
    />
  </UFormField>
  <table class="mt-4 w-full text-sm">
    <tbody>
      <tr
        v-for="(number, index) in found"
        :key="index"
      >
        <td class="py-1 font-mono">
          {{ number.national }}
        </td>
        <td class="py-1 font-mono text-muted">
          {{ number.international }}
        </td>
      </tr>
    </tbody>
  </table>
</template>
