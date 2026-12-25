<template>
  <section class="below-fold-section py-20 md:py-32 bg-white relative overflow-hidden">
    <!-- Decorative Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-5" style="background-image: radial-gradient(circle at 2px 2px, #1e3a8a 1px, transparent 0); background-size: 50px 50px;"></div>

    <div class="container-custom relative z-10">
      <div class="grid lg:grid-cols-2 gap-12 lg:gap-20">
        <!-- Left Column - Header -->
        <div class="lg:sticky lg:top-32 lg:self-start">
          <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
            Have Questions?
          </span>
          <h2 class="section-title mb-6 relative">
            Frequently Asked<br>Questions
            <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
          <p class="section-subtitle mb-8">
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
        <div class="space-y-4">
          <div
            v-for="(faq, index) in faqs"
            :key="faq.id"
            class="bg-cream rounded-xl overflow-hidden transition-all duration-300 border-2"
            :class="openIndex === index ? 'shadow-gold border-gold' : 'border-transparent hover:border-gold/30'"
          >
            <button
              @click="toggleFAQ(index)"
              class="w-full flex items-center justify-between p-5 text-left"
            >
              <span class="font-display font-semibold text-navy pr-4">
                {{ faq.question }}
              </span>
              <div
                class="w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 transition-all duration-300"
                :class="openIndex === index ? 'bg-gradient-to-r from-gold to-gold-dark rotate-45' : 'bg-gold/10'"
              >
                <svg
                  class="w-5 h-5 transition-colors"
                  :class="openIndex === index ? 'text-white' : 'text-gold'"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                </svg>
              </div>
            </button>
            <Transition
              enter-active-class="transition-all duration-300 ease-out"
              enter-from-class="opacity-0 max-h-0"
              enter-to-class="opacity-100 max-h-96"
              leave-active-class="transition-all duration-200 ease-in"
              leave-from-class="opacity-100 max-h-96"
              leave-to-class="opacity-0 max-h-0"
            >
              <div
                v-show="openIndex === index"
                class="overflow-hidden"
              >
                <div class="px-5 pb-5 text-body/70 leading-relaxed whitespace-pre-line border-l-4 border-gold ml-5">
                  {{ faq.answer }}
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
