<template>
  <section class="py-20 md:py-32 bg-cream relative overflow-hidden">
    <!-- Decorative Elements -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    
    <div class="container-custom">
      <!-- Header -->
      <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-6 mb-12">
        <div>
          <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
            Latest Updates
          </span>
          <h2 class="section-title mb-0 relative inline-block">
            Latest News
            <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
        </div>
        <RouterLink to="/news" class="btn-outline self-start md:self-auto">
          View All News
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
          </svg>
        </RouterLink>
      </div>

      <!-- News Grid -->
      <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
        <!-- Featured News Skeleton -->
        <div class="md:col-span-2 lg:col-span-2 card-royal glass overflow-hidden">
          <div class="grid md:grid-cols-2 h-full">
            <div class="skeleton h-64 md:h-full w-full"></div>
            <div class="p-8 space-y-4">
              <div class="skeleton h-4 w-1/4"></div>
              <div class="skeleton h-10 w-3/4"></div>
              <div class="skeleton h-20 w-full"></div>
              <div class="skeleton h-6 w-32"></div>
            </div>
          </div>
        </div>
        <!-- Regular News Skeletons -->
        <div v-for="i in 1" :key="i" class="card-royal glass overflow-hidden">
          <div class="skeleton h-48 w-full"></div>
          <div class="p-6 space-y-4">
            <div class="skeleton h-4 w-1/3"></div>
            <div class="skeleton h-6 w-full"></div>
            <div class="skeleton h-12 w-full"></div>
          </div>
        </div>
      </div>
      <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
        <!-- Featured News -->
        <TiltCard
          v-if="featuredNews"
          class="md:col-span-2 lg:col-span-2"
          :intensity="10"
        >
          <RouterLink
            :to="{ name: 'news-detail', params: { slug: featuredNews.slug } }"
            class="card-royal group block overflow-hidden h-full"
          >
            <div class="grid md:grid-cols-2 h-full">
              <div class="relative h-64 md:h-full overflow-hidden">
                <img
                  :src="featuredNews.image || 'https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800'"
                  :alt="featuredNews.title"
                  class="w-full h-full object-cover transition-transform duration-500"
                />
                <div class="absolute top-4 left-4">
                  <span class="px-3 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-xs font-medium rounded-full shadow-gold">
                    Featured
                  </span>
                </div>
                
                <!-- Gold Corner Accents -->
                <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
                <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
              </div>
              <div class="p-6 md:p-8 flex flex-col justify-center">
                <div class="flex items-center gap-4 text-sm text-body/60 mb-4">
                  <span class="flex items-center gap-1">
                    <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                    </svg>
                    {{ formatDate(featuredNews.published_date || featuredNews.created_at) }}
                  </span>
                  <span v-if="featuredNews.author" class="flex items-center gap-1">
                    <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                    </svg>
                    {{ featuredNews.author }}
                  </span>
                </div>
                <h3 class="font-display font-bold text-xl md:text-2xl text-navy mb-3 group-hover:text-gold transition-colors line-clamp-2">
                  {{ featuredNews.title }}
                </h3>
                <p class="text-body/70 mb-6 line-clamp-3">
                  {{ featuredNews.excerpt || featuredNews.content?.substring(0, 150) + '...' }}
                </p>
                <div class="inline-flex items-center text-gold font-medium group/link">
                  Read More
                  <svg class="w-4 h-4 ml-1 transition-transform group-hover/link:translate-x-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
                  </svg>
                </div>
              </div>
            </div>
          </RouterLink>
        </TiltCard>

        <!-- Regular News Items -->
        <TiltCard
          v-for="news in regularNews"
          :key="news.id"
          :intensity="15"
        >
          <RouterLink
            :to="{ name: 'news-detail', params: { slug: news.slug } }"
            class="card-royal group block h-full"
          >
            <div class="relative h-48 overflow-hidden">
              <img
                :src="news.image || 'https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800'"
                :alt="news.title"
                class="w-full h-full object-cover transition-transform duration-500"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-navy/50 to-transparent"></div>
              
              <!-- Gold Corner Accents -->
              <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
              <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
            </div>
            <div class="p-6">
              <div class="flex items-center gap-4 text-sm text-body/60 mb-3">
                <span class="flex items-center gap-1">
                  <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                  </svg>
                  {{ formatDate(news.published_date || news.created_at) }}
                </span>
              </div>
              <h3 class="font-display font-bold text-lg text-navy mb-2 group-hover:text-gold transition-colors line-clamp-2">
                {{ news.title }}
              </h3>
              <p class="text-body/70 text-sm line-clamp-2">
                {{ news.excerpt || news.content?.substring(0, 100) + '...' }}
              </p>
            </div>
          </RouterLink>
        </TiltCard>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import TiltCard from '@/components/TiltCard.vue'
import type { News } from '@/types'

const { getNews, loading } = useApi()

const newsList = ref<News[]>([])

const featuredNews = computed(() => newsList.value.find(n => n.is_featured))
const regularNews = computed(() => newsList.value.filter(n => !n.is_featured).slice(0, 3))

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
  const fetchedNews = await getNews()
  newsList.value = fetchedNews.slice(0, 4)
})
</script>
