<script setup lang="ts">
import sources from "../../../data/sources.json";

const { t, locale } = useI18n();
const localePath = useLocalePath();

useSeoMeta({
  title: "japan-phone",
  description: () => t("hero.description"),
  ogTitle: "japan-phone",
  ogDescription: () => t("hero.description"),
});

const blocks = sources.fixedLine.files.reduce((sum, file) => sum + file.rows, 0);
const stats = computed(() => [
  { value: blocks.toLocaleString(locale.value), label: t("stats.blocks") },
  { value: "5", label: t("stats.types") },
  { value: "3", label: t("stats.languages") },
  { value: sources.fixedLine.asOf, label: t("stats.asOf") },
]);

const features = computed(() =>
  [
    ["plan", "i-lucide-shield-check"],
    ["japanese", "i-lucide-languages"],
    ["extract", "i-lucide-text-search"],
    ["noguess", "i-lucide-circle-slash"],
    ["sources", "i-lucide-landmark"],
    ["languages", "i-lucide-code-xml"],
  ].map(([key, icon]) => ({
    title: t(`features.${key}.title`),
    description: t(`features.${key}.description`),
    icon,
  })),
);

const installs = [
  {
    label: "Node.js",
    slot: "node",
    code: `npm install @kurashina-design/japan-phone

import { normalize, extract } from "@kurashina-design/japan-phone";
normalize("〇三（五二五三）八一一一").national; // "03-5253-8111"
extract("日中は090-1234-5678まで").length;      // 1`,
  },
  {
    label: "Python",
    slot: "python",
    code: `pip install japan-phone

from japan_phone import extract, normalize
normalize("〇三（五二五三）八一一一").national  # "03-5253-8111"
len(extract("日中は090-1234-5678まで"))        # 1`,
  },
  {
    label: "Java",
    slot: "java",
    code: `<dependency>
  <groupId>jp.kurashina</groupId>
  <artifactId>japan-phone</artifactId>
  <version>1.0.0</version>
</dependency>

JapanPhone.normalize("〇三（五二五三）八一一一").get().getNational(); // "03-5253-8111"
JapanPhone.extract("日中は090-1234-5678まで").size();                // 1`,
  },
];

const { data: list } = await useExampleList();
const categories = computed(() => exampleCategories
  .map((category) => ({
    category,
    count: (list.value ?? []).filter((e) => e.category === category).length,
  }))
  .filter((c) => c.count));

const categoryIcons: Record<string, string> = {
  forms: "i-lucide-text-cursor-input",
  text: "i-lucide-text-search",
  data: "i-lucide-table",
  rules: "i-lucide-scale",
};

const comparison = computed(() => [
  { input: "03-1234-5678", japanPhone: locale.value === "ja" ? "不正" : "Invalid", libphonenumber: locale.value === "ja" ? "妥当" : "Valid" },
  { input: "090--1234-5678", japanPhone: locale.value === "ja" ? "不正" : "Invalid", libphonenumber: locale.value === "ja" ? "妥当" : "Valid" },
  { input: "〇九〇－一二三四－五六七八", japanPhone: "090-1234-5678", libphonenumber: locale.value === "ja" ? "解析不能" : "Cannot parse" },
]);
</script>

<template>
  <div>
    <div class="relative overflow-hidden">
      <div
        class="hero-waves pointer-events-none absolute inset-0 -z-10"
        aria-hidden="true"
      />
      <UPageHero
        :title="t('hero.title')"
        :description="t('hero.description')"
        :links="[
          { label: t('hero.examples'), to: localePath('/examples'), trailingIcon: 'i-lucide-arrow-right', size: 'xl' },
          { label: t('hero.start'), to: localePath('/docs/getting-started'), color: 'neutral', variant: 'subtle', size: 'xl' },
        ]"
        orientation="horizontal"
        :ui="{ title: 'break-keep' }"
      >
        <template #headline>
          <UBadge
            :label="t('hero.badge')"
            variant="subtle"
          />
        </template>
        <UCard
          variant="outline"
          class="bg-default/80 backdrop-blur"
        >
          <HeroTry />
        </UCard>
      </UPageHero>
    </div>

    <UContainer>
      <dl class="grid grid-cols-2 gap-px overflow-hidden rounded-xl border border-default bg-(--ui-border) sm:grid-cols-4">
        <div
          v-for="stat in stats"
          :key="stat.label"
          class="bg-default px-5 py-6 text-center"
        >
          <dt class="text-sm text-muted">
            {{ stat.label }}
          </dt>
          <dd class="mt-1 text-2xl font-semibold tabular-nums text-highlighted sm:text-3xl">
            {{ stat.value }}
          </dd>
        </div>
      </dl>
    </UContainer>

    <UPageSection
      :title="t('features.title')"
      :features="features"
    />

    <UPageSection
      :title="t('home.examples.title')"
      :description="t('home.examples.description')"
      :links="[{ label: t('home.examples.link'), to: localePath('/examples'), trailingIcon: 'i-lucide-arrow-right' }]"
    >
      <UPageGrid class="lg:grid-cols-4">
        <UPageCard
          v-for="c in categories"
          :key="c.category"
          :icon="categoryIcons[c.category]"
          :title="t(`examples.categories.${c.category}`)"
          :description="t(`examples.categoryDescriptions.${c.category}`)"
          :to="`${localePath('/examples')}#${c.category}`"
          variant="outline"
        >
          <template #footer>
            <span class="text-sm text-muted">{{ t('home.examples.count', { count: c.count }) }}</span>
          </template>
        </UPageCard>
      </UPageGrid>
    </UPageSection>

    <UPageSection
      :title="t('home.compare.title')"
      :description="t('home.compare.description')"
      :links="[{ label: t('home.compare.link'), to: localePath('/docs/libphonenumber'), trailingIcon: 'i-lucide-arrow-right' }]"
    >
      <div class="mx-auto w-full max-w-3xl overflow-x-auto rounded-lg border border-default">
        <table class="w-full text-sm">
          <thead class="bg-elevated/60 text-left">
            <tr>
              <th class="px-4 py-2 font-medium" />
              <th class="px-4 py-2 font-medium">
                japan-phone
              </th>
              <th class="px-4 py-2 font-medium">
                libphonenumber
              </th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="row in comparison"
              :key="row.input"
              class="border-t border-default"
            >
              <td class="px-4 py-2 font-mono">
                {{ row.input }}
              </td>
              <td class="px-4 py-2 font-mono text-highlighted">
                {{ row.japanPhone }}
              </td>
              <td class="px-4 py-2 font-mono text-muted">
                {{ row.libphonenumber }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </UPageSection>

    <UPageSection :title="t('install.title')">
      <UTabs
        :items="installs"
        class="mx-auto w-full max-w-3xl"
      >
        <template
          v-for="item in installs"
          :key="item.slot"
          #[item.slot]
        >
          <pre class="overflow-x-auto rounded-md bg-elevated p-4 text-sm"><code>{{ item.code }}</code></pre>
        </template>
      </UTabs>
    </UPageSection>

    <UPageSection
      :title="t('brand.title')"
      :description="t('brand.description')"
    >
      <template #headline>
        <div class="mb-2 flex justify-center">
          <BrandLogo class="h-8 sm:h-10" />
        </div>
      </template>
      <template #links>
        <UButton
          :label="t('brand.link')"
          to="https://github.com/kurashina-design"
          target="_blank"
          icon="i-simple-icons-github"
          color="neutral"
          variant="outline"
        />
      </template>
    </UPageSection>
  </div>
</template>
