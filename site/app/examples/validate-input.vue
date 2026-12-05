<script setup lang="ts">
import { normalize } from "@kurashina-design/japan-phone";

const input = ref("０３（５２５３）８１１１");
const number = computed(() => normalize(input.value));

const { t } = useI18n();

// Site helper: shows these values live next to the demo.
useDemoState({ number });
</script>

<template>
  <UFormField
    :label="t('demo.examples.validate-input.label')"
    :help="t('demo.examples.validate-input.help')"
    :error="input && !number ? t('demo.examples.validate-input.error') : false"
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
    <i18n-t
      keypath="demo.examples.validate-input.saved"
      scope="global"
    >
      <template #number>
        <code>{{ number.national }}</code>
      </template>
    </i18n-t>
  </p>
</template>
