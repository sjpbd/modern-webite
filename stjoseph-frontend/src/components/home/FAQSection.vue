<template>
  <section class="below-fold-section py-20 md:py-28 bg-white relative overflow-x-clip">
    <!-- Decorative Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-5 pointer-events-none" style="background-image: radial-gradient(circle at 2px 2px, #1e3a8a 1px, transparent 0); background-size: 50px 50px;"></div>

    <div class="container-custom relative z-10">
      <div class="grid lg:grid-cols-12 gap-10 lg:gap-16 items-start">
        <!-- Left Column - Header (Sticky) -->
        <div class="lg:col-span-5 lg:sticky lg:top-28">
          <span class="text-gold font-semibold text-xs uppercase tracking-[0.2em] mb-3 block">
            Have Questions?
          </span>
          <h2 class="section-title mb-5 relative">
            Frequently Asked Questions
            <span class="block w-20 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mt-4"></span>
          </h2>
          <p class="text-body/75 text-base md:text-lg leading-relaxed mb-8">
            Find answers to commonly asked questions about St. Joseph Province, 
            our mission, and how you can get involved.
          </p>
          <RouterLink to="/contact" class="btn-primary">
            Ask a Question
            <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
            </svg>
          </RouterLink>
        </div>

        <!-- Right Column - FAQ Items -->
        <div class="lg:col-span-7 space-y-3.5">
          <div
            v-for="(faq, index) in faqs"
            :key="faq.id"
            class="rounded-2xl overflow-hidden border transition-[background-color,border-color,box-shadow] duration-200"
            :class="openIndex === index ? 'bg-white border-gold/50 shadow-royal' : 'bg-cream/70 border-gold/15 hover:bg-cream hover:border-gold/35'"
          >
            <button
              type="button"
              @click="toggleFAQ(index)"
              :aria-expanded="openIndex === index"
              class="w-full flex items-center justify-between gap-4 p-5 sm:p-6 text-left"
            >
              <span class="font-display font-semibold text-base sm:text-lg text-navy leading-snug">
                {{ faq.question }}
              </span>
              <span
                class="w-9 h-9 rounded-full flex items-center justify-center flex-shrink-0 transition-[background-color,transform] duration-200"
                :class="openIndex === index ? 'bg-navy text-gold rotate-45' : 'bg-gold/15 text-gold-dark'"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                </svg>
              </span>
            </button>
            <Transition
              enter-active-class="transition-all duration-200 ease-out"
              enter-from-class="opacity-0 max-h-0"
              enter-to-class="opacity-100 max-h-96"
              leave-active-class="transition-all duration-150 ease-in"
              leave-from-class="opacity-100 max-h-96"
              leave-to-class="opacity-0 max-h-0"
            >
              <div v-show="openIndex === index" class="overflow-hidden">
                <div class="px-5 sm:px-6 pb-5 sm:pb-6">
                  <div class="pt-3.5 border-t border-gold/15 text-body/80 text-sm sm:text-base leading-relaxed whitespace-pre-line">
                    {{ faq.answer }}
                  </div>
                </div>
              </div>
            </Transition>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { FAQ } from '@/types'

const { getFAQs } = useApi()

const faqs = ref<FAQ[]>([])
const openIndex = ref<number | null>(0)

const toggleFAQ = (index: number) => {
  openIndex.value = openIndex.value === index ? null : index
}

onMounted(async () => {
  const fetchedFAQs = await getFAQs()
  faqs.value = fetchedFAQs
})
</script>
