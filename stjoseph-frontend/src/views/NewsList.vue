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
        <div class="max-w-2xl mx-auto mb-12">
          <div class="relative group">
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search news articles..."
              class="w-full pl-12 pr-4 py-4 rounded-full border-2 border-gold/20 focus:border-gold outline-none transition-all bg-white shadow-sm group-hover:shadow-md"
              @input="handleSearch"
            />
            <svg class="absolute left-4 top-1/2 -translate-y-1/2 w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
          </div>
        </div>

        <div v-if="loading" class="flex justify-center py-20">
          <div class="w-10 h-10 border-4 border-gold border-t-transparent rounded-full animate-spin"></div>
        </div>

        <div v-else-if="newsList.length > 0">
          <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-8 mb-12">
            <RouterLink
              v-for="newsItem in newsList"
              :key="newsItem.id"
              :to="{ name: 'news-detail', params: { slug: newsItem.slug } }"
              class="card-royal group block"
            >
              <div class="relative h-48 overflow-hidden">
                <img
                  :src="newsItem.image || 'https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800'"
                  :alt="newsItem.title"
                  class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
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
                    {{ formatDate(newsItem.published_date || newsItem.created_at) }}
                  </span>
                </div>
                <h3 class="font-display font-bold text-lg text-navy mb-2 group-hover:text-gold transition-colors line-clamp-2">
                  {{ newsItem.title }}
                </h3>
                <p class="text-body/70 text-sm line-clamp-2">
                  {{ newsItem.excerpt || newsItem.content?.substring(0, 100) + '...' }}
                </p>
              </div>
            </RouterLink>
          </div>

          <!-- Pagination -->
          <div v-if="totalPages > 1" class="flex justify-center items-center gap-4">
            <button
              :disabled="currentPage === 1"
              @click="changePage(currentPage - 1)"
              class="p-2 rounded-full border border-gold/30 text-gold disabled:opacity-30 disabled:cursor-not-allowed hover:bg-gold hover:text-white transition-all"
            >
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
              </svg>
            </button>
            <div class="flex items-center gap-2">
              <button
                v-for="page in totalPages"
                :key="page"
                @click="changePage(page)"
                class="w-10 h-10 rounded-full flex items-center justify-center transition-all font-medium"
                :class="currentPage === page ? 'bg-gold text-white shadow-gold' : 'text-navy hover:bg-gold/10'"
              >
                {{ page }}
              </button>
            </div>
            <button
              :disabled="currentPage === totalPages"
              @click="changePage(currentPage + 1)"
              class="p-2 rounded-full border border-gold/30 text-gold disabled:opacity-30 disabled:cursor-not-allowed hover:bg-gold hover:text-white transition-all"
            >
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </button>
          </div>
        </div>

        <div v-else class="text-center py-16">
          <div class="w-20 h-20 mx-auto mb-6 bg-gold/10 rounded-full flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
          </div>
          <h3 class="text-xl font-display font-semibold text-navy mb-2">No results found</h3>
          <p class="text-body/70">Try adjusting your search query or check back later for updates.</p>
          <button v-if="searchQuery" @click="clearSearch" class="mt-4 text-gold font-medium hover:underline">Clear search</button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import type { News } from '@/types'

const { getNewsPaginated, loading } = useApi()

const newsList = ref<News[]>([])
const searchQuery = ref('')
const currentPage = ref(1)
const totalPages = ref(1)
const itemsPerPage = 20 // Matches backend default

let searchTimeout: any = null

const fetchNews = async () => {
  const data = await getNewsPaginated(currentPage.value, searchQuery.value)
  newsList.value = data.results
  totalPages.value = Math.ceil(data.count / itemsPerPage)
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

const formatDate = (dateString: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

onMounted(() => {
  fetchNews()
})
</script>