<template>
  <section class="below-fold-section py-20 md:py-28 bg-cream relative overflow-hidden">
    <!-- Decorative Elements -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    
    <div class="container-custom">
      <!-- Header + Slider Controls -->
      <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-6 mb-10">
        <div>
          <span class="text-gold font-medium text-sm uppercase tracking-wider mb-3 block">
            Latest Updates
          </span>
          <h2 class="section-title mb-0 relative inline-block">
            Latest News
            <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
        </div>

        <div class="flex items-center gap-3 self-start md:self-auto">
          <!-- Slider Prev / Pause / Next Controls -->
          <div v-if="maxIndex > 0" class="flex items-center gap-2 mr-1">
            <button
              type="button"
              @click="prevSlide"
              aria-label="Previous news"
              class="w-10 h-10 rounded-full bg-white border border-gold/30 text-navy hover:bg-gold hover:text-white hover:border-gold transition-colors flex items-center justify-center shadow-sm"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
              </svg>
            </button>
            <button
              type="button"
              @click="toggleAutoPlay"
              :aria-label="isPaused ? 'Play news slider' : 'Pause news slider'"
              :title="isPaused ? 'Play slider' : 'Pause slider'"
              class="w-10 h-10 rounded-full bg-white border border-gold/30 text-navy hover:bg-gold hover:text-white hover:border-gold transition-colors flex items-center justify-center shadow-sm"
            >
              <svg v-if="isPaused" class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
                <path d="M8 5v14l11-7z" />
              </svg>
              <svg v-else class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
                <path d="M6 5h4v14H6zm8 0h4v14h-4z" />
              </svg>
            </button>
            <button
              type="button"
              @click="nextSlide"
              aria-label="Next news"
              class="w-10 h-10 rounded-full bg-white border border-gold/30 text-navy hover:bg-gold hover:text-white hover:border-gold transition-colors flex items-center justify-center shadow-sm"
            >
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </button>
          </div>

          <RouterLink to="/news" class="btn-outline">
            View All News
            <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
            </svg>
          </RouterLink>
        </div>
      </div>

      <!-- Loading Skeletons -->
      <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div v-for="i in 3" :key="i" class="card-royal overflow-hidden">
          <div class="skeleton h-52 w-full"></div>
          <div class="p-6 space-y-3">
            <div class="skeleton h-4 w-1/3"></div>
            <div class="skeleton h-6 w-full"></div>
            <div class="skeleton h-12 w-full"></div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-else-if="newsList.length === 0" class="text-center py-12 bg-white/70 rounded-2xl border border-gold/15">
        <p class="text-body/70">No news updates available at the moment.</p>
      </div>

      <!-- Auto-Advancing News Slider -->
      <div
        v-else
        class="relative"
        @mouseenter="handleMouseEnter"
        @mouseleave="handleMouseLeave"
      >
        <div class="overflow-hidden -mx-3 py-2">
          <div
            class="flex transition-transform duration-700 ease-[cubic-bezier(0.22,1,0.36,1)]"
            :style="{ transform: `translate3d(-${(currentIndex * 100) / cardsPerView}%, 0, 0)` }"
          >
            <div
              v-for="news in newsList"
              :key="news.id"
              class="px-3 flex-shrink-0"
              :style="{ width: `${100 / cardsPerView}%` }"
            >
              <RouterLink
                :to="{ name: 'news-detail', params: { slug: news.slug } }"
                class="card-royal group flex flex-col h-full"
              >
                <div class="relative aspect-[16/10] overflow-hidden bg-gradient-to-br from-navy via-royal-blue-dark to-navy">
                  <img
                    v-if="(news.image || fallbackImage) && !failedImages[news.id]"
                    :src="news.image || fallbackImage"
                    :alt="news.title"
                    loading="lazy"
                    decoding="async"
                    @error="failedImages[news.id] = true"
                    class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                  />
                  <div v-else class="w-full h-full flex flex-col items-center justify-center p-6 text-center">
                    <span class="text-gold/50 text-3xl font-serif mb-2">✝</span>
                    <span class="text-xs uppercase tracking-widest text-gold/80 font-semibold">St. Joseph Province</span>
                  </div>

                  <div class="absolute inset-0 bg-gradient-to-t from-navy/55 via-transparent to-transparent pointer-events-none"></div>

                  <div v-if="news.is_featured" class="absolute top-3.5 left-3.5">
                    <span class="px-3 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-xs font-semibold rounded-full shadow-gold">
                      Featured
                    </span>
                  </div>
                </div>

                <div class="p-6 flex-1 flex flex-col">
                  <div class="flex items-center gap-4 text-xs text-body/60 mb-2.5">
                    <span class="flex items-center gap-1.5">
                      <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                      </svg>
                      {{ formatDate(news.published_date || news.created_at) }}
                    </span>
                  </div>

                  <h3 class="font-display font-bold text-lg text-navy mb-2 group-hover:text-gold transition-colors line-clamp-2 leading-snug">
                    {{ news.title }}
                  </h3>

                  <p class="text-body/70 text-sm line-clamp-2 mb-4 flex-1">
                    {{ getExcerpt(news) }}
                  </p>

                  <div class="inline-flex items-center text-sm text-gold-dark font-semibold mt-auto">
                    Read More
                    <svg class="w-4 h-4 ml-1.5 transition-transform duration-300 group-hover:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
                    </svg>
                  </div>
                </div>
              </RouterLink>
            </div>
          </div>
        </div>

        <!-- Pagination Dots -->
        <div v-if="maxIndex > 0" class="flex justify-center items-center gap-2 mt-6">
          <button
            v-for="idx in maxIndex + 1"
            :key="idx"
            type="button"
            @click="goToSlide(idx - 1)"
            :aria-label="`Go to news slide ${idx}`"
            class="h-2 rounded-full transition-all duration-300"
            :class="currentIndex === idx - 1 ? 'w-7 bg-gold' : 'w-2 bg-navy/20 hover:bg-navy/40'"
          />
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { News } from '@/types'

const { getNews, loading } = useApi()

const fallbackImage = 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=800'
const newsList = ref<News[]>([])
const failedImages = ref<Record<number, boolean>>({})
const currentIndex = ref(0)
const cardsPerView = ref(3)
const prefersReducedMotion = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches
const isPaused = ref(prefersReducedMotion)
const isHovered = ref(false)
let sliderTimer: ReturnType<typeof setInterval> | null = null

const maxIndex = computed(() => Math.max(0, newsList.value.length - cardsPerView.value))

const updateCardsPerView = () => {
  if (typeof window === 'undefined') return
  if (window.innerWidth >= 1024) {
    cardsPerView.value = 3
  } else if (window.innerWidth >= 768) {
    cardsPerView.value = 2
  } else {
    cardsPerView.value = 1
  }
  if (currentIndex.value > maxIndex.value) {
    currentIndex.value = maxIndex.value
  }
}

const nextSlide = () => {
  if (maxIndex.value === 0) return
  currentIndex.value = currentIndex.value >= maxIndex.value ? 0 : currentIndex.value + 1
}

const prevSlide = () => {
  if (maxIndex.value === 0) return
  currentIndex.value = currentIndex.value <= 0 ? maxIndex.value : currentIndex.value - 1
}

const goToSlide = (idx: number) => {
  currentIndex.value = Math.min(Math.max(0, idx), maxIndex.value)
}

const startAutoPlay = () => {
  stopAutoPlay()
  if (isPaused.value || isHovered.value || maxIndex.value === 0) return
  sliderTimer = setInterval(nextSlide, 5000)
}

const stopAutoPlay = () => {
  if (sliderTimer) {
    clearInterval(sliderTimer)
    sliderTimer = null
  }
}

const toggleAutoPlay = () => {
  isPaused.value = !isPaused.value
  if (isPaused.value) {
    stopAutoPlay()
  } else {
    startAutoPlay()
  }
}

const handleMouseEnter = () => {
  isHovered.value = true
  stopAutoPlay()
}

const handleMouseLeave = () => {
  isHovered.value = false
  startAutoPlay()
}

const stripHtml = (html: string) => html.replace(/<[^>]*>/g, '').trim()

const getExcerpt = (news: News) => {
  if (news.excerpt) return news.excerpt
  const plain = stripHtml(news.content || '')
  return plain.length > 110 ? `${plain.slice(0, 110)}...` : plain
}

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

onMounted(async () => {
  updateCardsPerView()
  window.addEventListener('resize', updateCardsPerView, { passive: true })

  const fetchedNews = await getNews()
  newsList.value = fetchedNews.slice(0, 9)
  startAutoPlay()
})

onUnmounted(() => {
  stopAutoPlay()
  window.removeEventListener('resize', updateCardsPerView)
})
</script>
