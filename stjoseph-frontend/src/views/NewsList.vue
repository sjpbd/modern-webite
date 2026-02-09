<template>
  <div class="bg-cream min-h-screen pt-[76px]">
    <PageHeader
      title="Our Latest News & Updates"
      subtitle="Stay informed with the latest happenings and announcements from our community."
      image="https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=1920"
    />

    <section class="py-16 md:py-24">
      <div class="container-custom">
        <!-- Search Bar -->
        <ScrollReveal>
          <div class="max-w-2xl mx-auto mb-16">
            <div class="relative group">
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Search news articles..."
                class="w-full pl-14 pr-6 py-5 rounded-2xl border-2 border-gold/10 focus:border-gold outline-none transition-all bg-white shadow-royal group-hover:shadow-gold/20 text-navy placeholder:text-navy/40"
                @input="handleSearch"
              />
              <svg class="absolute left-5 top-1/2 -translate-y-1/2 w-6 h-6 text-gold transition-transform group-focus-within:scale-110" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
          </div>
        </ScrollReveal>

        <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-10 mb-12">
          <SkeletonCard v-for="i in 6" :key="i" />
        </div>

        <div v-else-if="newsList.length > 0">
          <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-10 mb-16">
            <ScrollReveal
              v-for="(newsItem, index) in newsList"
              :key="newsItem.id"
              :delay="index % 3 * 0.1"
            >
              <TiltCard :intensity="8" :scale="1.02">
                <RouterLink
                  :to="{ name: 'news-detail', params: { slug: newsItem.slug } }"
                  class="group flex flex-col h-full bg-white rounded-2xl overflow-hidden shadow-royal hover:shadow-gold transition-all duration-500"
                >
                  <div class="relative h-56 overflow-hidden">
                    <img
                      :src="newsItem.image || 'https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800'"
                      :alt="newsItem.title"
                      class="w-full h-full object-cover transition-transform duration-700"
                    />
                    <div class="absolute inset-0 bg-gradient-to-t from-navy/60 to-transparent"></div>
                    
                    <!-- Date Badge -->
                    <div class="absolute top-4 left-4 bg-white/90 backdrop-blur-sm px-3 py-1.5 rounded-lg shadow-sm">
                      <div class="text-navy font-bold text-xs">{{ formatDate(newsItem.published_date || newsItem.created_at, { month: 'short' }) }}</div>
                      <div class="text-gold font-bold text-sm">{{ formatDate(newsItem.published_date || newsItem.created_at, { day: 'numeric' }) }}</div>
                    </div>
                  </div>

                  <div class="p-8 flex-1 flex flex-col">
                    <h3 class="font-display font-bold text-xl text-navy mb-4 group-hover:text-gold transition-colors line-clamp-2 leading-tight">
                      {{ newsItem.title }}
                    </h3>
                    <p class="text-body/70 text-sm line-clamp-3 mb-6 flex-1">
                      {{ newsItem.excerpt || truncate(newsItem.content, 120) }}
                    </p>
                    
                    <div class="flex items-center justify-between pt-6 border-t border-gold/10 mt-auto">
                      <span class="text-gold font-bold text-sm flex items-center gap-2 group-hover:gap-3 transition-all">
                        Read More
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
                        </svg>
                      </span>
                    </div>
                  </div>
                </RouterLink>
              </TiltCard>
            </ScrollReveal>
          </div>

          <!-- Pagination -->
          <ScrollReveal v-if="totalPages > 1">
            <div class="flex justify-center items-center gap-4">
              <button
                :disabled="currentPage === 1"
                @click="changePage(currentPage - 1)"
                class="p-3 rounded-xl border-2 border-gold/20 text-gold disabled:opacity-30 disabled:cursor-not-allowed hover:bg-gold hover:text-white transition-all transform hover:scale-110"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
                </svg>
              </button>
              
              <div class="flex items-center gap-3">
                <button
                  v-for="page in totalPages"
                  :key="page"
                  @click="changePage(page)"
                  class="w-12 h-12 rounded-xl flex items-center justify-center transition-all font-bold text-sm transform hover:scale-110"
                  :class="currentPage === page ? 'bg-gold text-white shadow-gold' : 'bg-white text-navy border-2 border-gold/10 hover:border-gold'"
                >
                  {{ page }}
                </button>
              </div>

              <button
                :disabled="currentPage === totalPages"
                @click="changePage(currentPage + 1)"
                class="p-3 rounded-xl border-2 border-gold/20 text-gold disabled:opacity-30 disabled:cursor-not-allowed hover:bg-gold hover:text-white transition-all transform hover:scale-110"
              >
                <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                </svg>
              </button>
            </div>
          </ScrollReveal>
        </div>

        <div v-else class="text-center py-24">
          <ScrollReveal>
            <div class="w-24 h-24 mx-auto mb-8 bg-gold/10 rounded-full flex items-center justify-center">
              <svg class="w-12 h-12 text-gold animate-bounce-slow" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </div>
            <h3 class="text-2xl font-display font-bold text-navy mb-3">No results found</h3>
            <p class="text-body/70 text-lg">Try adjusting your search query or check back later for updates.</p>
            <button v-if="searchQuery" @click="clearSearch" class="mt-8 btn-outline">Clear search</button>
          </ScrollReveal>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import { useFormatter } from '@/composables/useFormatter'
import PageHeader from '@/components/PageHeader.vue'
import SkeletonCard from '@/components/SkeletonCard.vue'
import ScrollReveal from '@/components/ScrollReveal.vue'
import TiltCard from '@/components/TiltCard.vue'
import type { News } from '@/types'

const { getNewsPaginated, loading } = useApi()
const { formatDate, truncate } = useFormatter()

const newsList = ref<News[]>([])
const searchQuery = ref('')
const currentPage = ref(1)
const totalPages = ref(1)
const itemsPerPage = 20

let searchTimeout: any = null

const fetchNews = async () => {
  try {
    const data = await getNewsPaginated(currentPage.value, searchQuery.value)
    newsList.value = data.results
    totalPages.value = Math.ceil(data.count / itemsPerPage)
  } catch (error) {
    console.error('Failed to fetch news:', error)
  }
}

const handleSearch = () => {
  if (searchTimeout) clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    currentPage.value = 1
    fetchNews()
  }, 500)
}

const clearSearch = () => {
  searchQuery.value = ''
  currentPage.value = 1
  fetchNews()
}

const changePage = (page: number) => {
  currentPage.value = page
  fetchNews()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

onMounted(() => {
  fetchNews()
})
</script>