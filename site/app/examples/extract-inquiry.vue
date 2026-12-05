<script setup lang="ts">
import { extract } from "@kurashina-design/japan-phone";

const message = ref("お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。");
const found = computed(() => extract(message.value));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ found });
</script>

<template>
  <UFormField :label="t('demo.examples.extract-inquiry.label')">
    <UTextarea
      v-model="message"
      :rows="4"
      class="w-full"
    />
  </UFormField>
  <div class="mt-4 flex flex-wrap gap-2">
    <UBadge
      v-for="(number, index) in found"
      :key="index"
      :label="number.national"
      :icon="number.type === 'mobile' ? 'i-lucide-smartphone' : 'i-lucide-phone'"
      variant="subtle"
      size="lg"
    />
    <span
      v-if="!found.length"
      class="text-sm text-muted"
    >{{ t('demo.examples.extract-inquiry.none') }}</span>
  </div>
</template>
