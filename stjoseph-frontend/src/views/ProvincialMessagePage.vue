<template>
  <div class="min-h-screen bg-cream font-body">
    <PageHeader 
      title="Message from the Provincial" 
      subtitle="Leading with Faith, Serving with Love"
      image="https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1920"
    />

    <section class="py-14 md:py-24 bg-gradient-to-b from-white via-cream to-cream relative overflow-hidden">
      <!-- Subtle Background Glows (Zero-cost radial gradients) -->
      <div class="absolute inset-0 pointer-events-none">
        <div class="absolute right-1/4 top-16 w-96 h-96 rounded-full" style="background: radial-gradient(circle, rgba(212,175,55,0.08) 0%, transparent 70%);"></div>
        <div class="absolute left-1/4 bottom-16 w-80 h-80 rounded-full" style="background: radial-gradient(circle, rgba(30,58,138,0.06) 0%, transparent 70%);"></div>
      </div>

      <div class="container-custom relative z-10">
        <div class="max-w-6xl mx-auto grid lg:grid-cols-12 gap-8 lg:gap-12 items-start">

          <!-- Left Sticky Sidebar: Portrait, Identity & Founder Quote -->
          <aside class="lg:col-span-4 lg:sticky lg:top-24 space-y-6">
            <div class="bg-white rounded-2xl shadow-royal p-5 border border-gold/20">
              <!-- Framed Portrait -->
              <div class="relative aspect-[4/5] rounded-xl overflow-hidden bg-gradient-to-br from-navy/10 to-gold/10 mb-5">
                <img
                  v-if="provincialImageUrl && !imgFailed"
                  :src="provincialImageUrl"
                  :alt="siteInfo?.provincial_name || 'Provincial Superior'"
                  decoding="async"
                  @error="imgFailed = true"
                  class="w-full h-full object-cover object-top"
                />
                <div v-else class="w-full h-full flex flex-col items-center justify-center p-6 text-center bg-gradient-to-br from-navy via-royal-blue-dark to-navy">
                  <span class="text-gold/50 text-4xl font-serif mb-2">✝</span>
                  <span class="text-xs uppercase tracking-widest text-gold font-semibold">Provincial Superior</span>
                </div>
                <div class="absolute inset-x-0 bottom-0 h-16 bg-gradient-to-t from-navy/35 to-transparent pointer-events-none"></div>
              </div>

              <!-- Identity -->
              <div class="text-center">
                <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-gold/10 text-gold-dark font-semibold text-xs uppercase tracking-wider border border-gold/20 mb-3">
                  Provincial Superior
                </span>
                <h2 class="font-display font-bold text-xl md:text-2xl text-navy leading-snug">
                  {{ siteInfo?.provincial_name || 'Br. Ripon James Gomes, CSC' }}
                </h2>
                <p class="text-sm text-body/70 mt-1">
                  Congregation of Holy Cross
                </p>
                <p class="text-xs text-gold-dark font-medium mt-0.5">
                  St. Joseph Province, Bangladesh
                </p>
              </div>
            </div>

            <!-- Founder Quote Card -->
            <div class="bg-gradient-to-br from-navy via-royal-blue-dark to-navy rounded-2xl p-6 text-white shadow-royal border border-gold/25 relative overflow-hidden">
              <div class="absolute -bottom-5 -right-3 text-gold/10 text-7xl font-serif select-none pointer-events-none leading-none">✝</div>
              <svg class="w-7 h-7 text-gold/50 mb-3" fill="currentColor" viewBox="0 0 24 24">
                <path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z" />
              </svg>
              <blockquote class="font-display italic text-base text-white/95 leading-relaxed mb-3 relative z-10">
                &ldquo;We must not only be men of prayer, but men whose prayer is effective.&rdquo;
              </blockquote>
              <p class="text-xs uppercase tracking-wider text-gold font-semibold relative z-10">
                — Blessed Basil Moreau, CSC
              </p>
              <p class="text-[11px] text-white/60 mt-0.5 relative z-10">
                Founder, Congregation of Holy Cross
              </p>
            </div>
          </aside>

          <!-- Right Column: Editorial Letter -->
          <article class="lg:col-span-8 bg-white rounded-2xl shadow-royal p-7 sm:p-10 md:p-12 border border-gold/20">
            <!-- Letter Header -->
            <div class="border-b border-gold/20 pb-6 mb-8">
              <span class="text-xs uppercase tracking-[0.2em] text-gold font-semibold block mb-2">
                Office of the Provincial
              </span>
              <h3 class="font-display font-bold text-2xl sm:text-3xl text-navy">
                A Word of Welcome &amp; Mission
              </h3>
            </div>

            <!-- Letter Paragraphs -->
            <div class="space-y-5 text-body/85 text-base sm:text-[17px] leading-relaxed">
              <p
                v-for="(para, idx) in messageParagraphs"
                :key="idx"
                :class="idx === 0 ? 'text-lg text-navy/90 font-medium' : ''"
              >
                {{ para }}
              </p>
            </div>

            <!-- Signature Block -->
            <div class="mt-10 pt-8 border-t border-gold/20 flex flex-col sm:flex-row sm:items-center justify-between gap-6">
              <div>
                <p class="text-xs uppercase tracking-widest text-body/50 mb-1">In Holy Cross,</p>
                <p class="font-display font-bold text-lg text-navy">
                  {{ siteInfo?.provincial_name || 'Br. Ripon James Gomes, CSC' }}
                </p>
                <p class="text-sm text-gold-dark font-medium">
                  Provincial · St. Joseph Province, Bangladesh
                </p>
              </div>

              <div class="flex flex-wrap gap-3">
                <RouterLink to="/about" class="btn-outline text-sm px-5 py-2.5">
                  About Us
                </RouterLink>
                <RouterLink to="/ministries" class="btn-primary text-sm px-5 py-2.5">
                  Our Ministries
                </RouterLink>
              </div>
            </div>
          </article>

        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import type { SiteInfo } from '@/types'

const { getSiteInfo } = useApi()
const siteInfo = ref<SiteInfo | null>(null)
const imgFailed = ref(false)

const provincialImageUrl = computed(() => {
  return siteInfo.value?.provincial_image_url || siteInfo.value?.provincial_image || ''
})

const fallbackParagraphs = [
  'Welcome to the St. Joseph Province website. It is my great joy to welcome you to our community online. As Brothers of Holy Cross, we are dedicated to the mission of education and service, following the footsteps of our founder, Blessed Basil Moreau.',
  'Our province has been a beacon of hope in Bangladesh since 1853, establishing schools, rehabilitation centers, and pastoral ministries to serve the people of God. We strive to educate hearts and minds, building a society based on justice and love.',
  'Through our various apostolates, we continue the mission of Holy Cross—to make God known, loved, and served. We invite you to journey with us as we serve the marginalized, educate the young, and bring hope to those in need.',
  'I invite you to explore our website to learn more about our ministries, our history, and our brothers who have dedicated their lives to serving Christ in others. May God bless you abundantly.',
]

const messageParagraphs = computed(() => {
  const raw = siteInfo.value?.provincial_message?.trim()
  if (!raw) return fallbackParagraphs
  return raw
    .split(/\r?\n\s*\r?\n/)
    .map((p) => p.trim())
    .filter(Boolean)
})

onMounted(async () => {
  siteInfo.value = await getSiteInfo()
})
</script>
