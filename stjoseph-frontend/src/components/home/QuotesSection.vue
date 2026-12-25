<template>
  <section class="below-fold-section py-20 md:py-32 bg-navy relative overflow-hidden">
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-10 pointer-events-none">
      <div class="absolute top-1/4 left-1/4 w-96 h-96 rounded-full" style="background: radial-gradient(circle, rgba(212,175,55,0.5) 0%, transparent 70%);"></div>
      <div class="absolute bottom-1/4 right-1/4 w-64 h-64 rounded-full" style="background: radial-gradient(circle, rgba(30,58,138,0.6) 0%, transparent 70%);"></div>
    </div>
    
    <!-- Decorative Pattern Overlay -->
    <div class="absolute inset-0 opacity-5" style="background-image: url('data:image/svg+xml,%3Csvg width=\'60\' height=\'60\' viewBox=\'0 0 60 60\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cg fill=\'none\' fill-rule=\'evenodd\'%3E%3Cg fill=\'%23d4af37\' fill-opacity=\'1\'%3E%3Cpath d=\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E');"></div>
    
    <!-- Gold Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>

    <div class="container-custom relative z-10">
      <div class="max-w-4xl mx-auto text-center">
        <!-- Quote Icon -->
        <div class="mb-8">
          <div class="w-20 h-20 mx-auto rounded-full bg-gold/20 flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="currentColor" viewBox="0 0 24 24">
              <path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z"/>
            </svg>
          </div>
        </div>

        <!-- Quote Content -->
        <Transition
          mode="out-in"
          enter-active-class="transition-all duration-500 ease-out"
          enter-from-class="opacity-0 translate-y-4"
          enter-to-class="opacity-100 translate-y-0"
          leave-active-class="transition-all duration-300 ease-in"
          leave-from-class="opacity-100 translate-y-0"
          leave-to-class="opacity-0 -translate-y-4"
        >
          <div :key="currentQuote">
            <blockquote class="text-2xl md:text-3xl lg:text-4xl font-accent text-white leading-relaxed mb-8 drop-shadow-lg">
              "{{ quotes[currentQuote]?.text }}"
            </blockquote>
            
            <!-- Gold Divider -->
            <div class="flex items-center justify-center gap-4 mb-6">
              <div class="w-16 h-px bg-gradient-to-r from-transparent to-gold"></div>
              <span class="text-gold text-2xl">✝</span>
              <div class="w-16 h-px bg-gradient-to-l from-transparent to-gold"></div>
            </div>
            
            <div class="text-white/90">
              <p class="font-display font-semibold text-xl text-gold">{{ quotes[currentQuote]?.author }}</p>
              <p class="text-sm text-white/60">{{ quotes[currentQuote]?.author_title }}</p>
            </div>
          </div>
        </Transition>

        <!-- Navigation Dots -->
        <div class="flex justify-center gap-3 mt-12">
          <button
            v-for="(_, index) in quotes"
            :key="index"
            @click="goToQuote(index)"
            class="h-3 rounded-full transition-all duration-300"
            :class="currentQuote === index ? 'bg-gold w-10 shadow-gold' : 'bg-white/30 hover:bg-white/50'"
          />
        </div>
      </div>
    </div>
    
    <!-- Gold Bottom Border -->
    <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { Quote } from '@/types'

const { getQuotes } = useApi()

const quotes = ref<Quote[]>([
  {
    id: 1,
    text: 'How we educate the mind will change with the times; how we cultivate the heart is and will remain timeless.',
    author: 'Blessed Basil Moreau',
    author_title: 'Founder of the Congregation of Holy Cross',
  },
  {
    id: 2,
    text: 'People who suffer have something to offer to God. When they succeed in enduring their suffering, that is a daily miracle.',
    author: 'Saint André Bessette',
    author_title: 'Miracle Worker & Healer',
  },
  {
    id: 3,
    text: 'If families give Our Lady fifteen minutes a day by reciting the Rosary, I assure them that their homes will become, by God\'s grace, peaceful places.',
    author: 'Venerable Patrick Peyton',
    author_title: 'The Rosary Priest',
  },
])

const currentQuote = ref(0)
let autoPlayInterval: ReturnType<typeof setInterval> | null = null

const goToQuote = (index: number) => {
  currentQuote.value = index
  resetAutoPlay()
}

const nextQuote = () => {
  currentQuote.value = (currentQuote.value + 1) % quotes.value.length
}

const resetAutoPlay = () => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
  autoPlayInterval = setInterval(nextQuote, 8000)
}

onMounted(async () => {
  const fetchedQuotes = await getQuotes()
  if (fetchedQuotes.length > 0) {
    quotes.value = fetchedQuotes
  }
  resetAutoPlay()
})

onUnmounted(() => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
})
</script>
