<script setup lang="ts">
import { loadExample } from '~/examples'

const props = defineProps<{ name: string }>()
const { t } = useI18n()

const demo = computed(() => loadExample(props.name))
</script>

<template>
  <UCard
    :ui="{ body: 'p-4 sm:p-6' }"
    variant="outline"
  >
    <template #header>
      <div class="flex items-center gap-2 text-sm font-medium">
        <UIcon
          name="i-lucide-play"
          class="size-4 text-primary"
        />
        {{ t('examples.tryIt') }}
      </div>
    </template>
    <DemoFrame>
      <component :is="demo" />
    </DemoFrame>
  </UCard>
</template>
