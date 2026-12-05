<script setup lang="ts">
import { extract, normalize } from "@kurashina-design/japan-phone";

const { t } = useI18n();
const input = ref("電話：〇三（五二五三）八一一一（代表）");
const number = computed(() => normalize(input.value));
const found = computed(() => extract(input.value));
const fields = computed(() => number.value
  ? (["national", "digits", "international", "type"] as const).map((key) => ({ key, value: number.value![key] }))
  : []);
</script>

<template>
  <div class="space-y-4">
    <div>
      <p class="mb-1 text-sm font-medium text-highlighted">
        {{ t('hero.demoTitle') }}
      </p>
      <UTextarea
        v-model="input"
        :placeholder="t('hero.demoPlaceholder')"
        :rows="3"
        autoresize
        class="w-full"
        :aria-label="t('hero.demoPlaceholder')"
      />
      <p class="mt-1 text-xs text-muted">
        {{ t('hero.demoHint') }}
      </p>
    </div>

    <div>
      <p class="mb-1 font-mono text-xs text-muted">
        normalize(…)
      </p>
      <dl
        v-if="number"
        class="grid grid-cols-[auto_1fr] gap-x-4 gap-y-1 text-sm"
      >
        <template
          v-for="field in fields"
          :key="field.key"
        >
          <dt class="font-mono text-muted">
            {{ field.key }}
          </dt>
          <dd class="font-mono text-highlighted">
            {{ field.value ?? 'null' }}
          </dd>
        </template>
      </dl>
      <p
        v-else
        class="text-sm text-muted"
      >
        {{ t('hero.invalid') }}
      </p>
    </div>

    <div>
      <p class="mb-1 font-mono text-xs text-muted">
        extract(…)
      </p>
      <div
        v-if="found.length"
        class="flex flex-wrap gap-1.5"
      >
        <UBadge
          v-for="(item, index) in found"
          :key="index"
          :label="item.national"
          :title="t(`types.${item.type}`)"
          variant="subtle"
          class="font-mono"
        />
      </div>
      <p
        v-else
        class="text-sm text-muted"
      >
        {{ t('hero.none') }}
      </p>
    </div>
  </div>
</template>
