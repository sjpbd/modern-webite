<template>
  <div>
    <!-- Article Header -->
    <section class="relative bg-navy text-white py-16 md:py-20 overflow-hidden">
      <!-- Decorative Pattern (optional, adjust color if needed) -->
      <div class="absolute inset-0 opacity-10" style="background-image: url('data:image/svg+xml,%3Csvg width=\'60\' height=\'60\' viewBox=\'0 0 60 60\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cg fill=\'none\' fill-rule=\'evenodd\'%3E%3Cg fill=\'%23d4af37\' fill-opacity=\'1\'%3E%3Cpath d=\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E');"></div>
      
      <!-- Gold Top Border -->
      <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>

      <div class="container-custom relative z-10">
        <div class="max-w-4xl mx-auto">
          <RouterLink
            to="/news"
            class="inline-flex items-center text-white/80 hover:text-gold mb-4 transition-colors"
          >
            <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
            </svg>
            Back to News
          </RouterLink>
          
          <div class="w-20 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mb-4"></div>
          
          <h1 class="text-3xl md:text-4xl lg:text-5xl font-accent font-bold text-white mb-4 drop-shadow-lg">
            {{ news?.title }}
          </h1>
          <div class="flex flex-wrap items-center gap-4 text-white/80">
            <span v-if="news?.author" class="flex items-center gap-2">
              <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
              </svg>
              {{ news.author }}
            </span>
            <span class="flex items-center gap-2">
              <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
              </svg>
              {{ formatDate(news?.published_date || news?.created_at) }}
            </span>
          </div>
        </div>
      </div>
      
      <!-- Gold Bottom Border -->
      <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    </section>

    <!-- Article Content -->
    <section class="py-16 md:py-24 bg-cream">
      <div class="container-custom">
        <div v-if="loading" class="max-w-4xl mx-auto space-y-8 animate-pulse">
          <div class="skeleton h-12 w-3/4 mb-4"></div>
          <div class="flex gap-4 mb-8">
            <div class="skeleton h-6 w-32 rounded-full"></div>
            <div class="skeleton h-6 w-32 rounded-full"></div>
          </div>
          <div class="skeleton aspect-video w-full rounded-2xl mb-10"></div>
          <div class="bg-white rounded-2xl p-8 md:p-12 space-y-4">
            <div class="skeleton h-6 w-full"></div>
            <div class="skeleton h-6 w-full"></div>
            <div class="skeleton h-6 w-5/6"></div>
            <div class="skeleton h-6 w-full"></div>
            <div class="skeleton h-6 w-4/6"></div>
          </div>
        </div>
        <div v-else-if="error && !loading" class="text-center py-20">
          <h3 class="text-xl font-display font-semibold text-red-600 mb-2">Error loading news</h3>
          <p class="text-body/70">A network error occurred or the server is unreachable. Please try again later.</p>
          <p class="text-sm text-red-400 mt-2">{{ error }}</p>
        </div>
        <div v-else-if="news" class="max-w-4xl mx-auto">
          <!-- Featured Image for Article -->
          <div v-if="news.image" class="mb-10 rounded-2xl overflow-hidden shadow-xl border border-gray-100">
            <img 
              :src="news.image" 
              :alt="news.title" 
              class="w-full h-auto object-cover"
            />
          </div>

          <div class="bg-white rounded-2xl shadow-royal p-8 md:p-12 border border-gold/20">
            <div class="prose prose-lg max-w-none text-body/80 leading-relaxed" v-html="news?.content">
            </div>
          </div>

          <!-- Share -->
          <div class="mt-8 flex items-center justify-between">
            <RouterLink
              to="/news"
              class="inline-flex items-center text-gold hover:underline font-medium"
            >
              <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
              </svg>
              Back to News
            </RouterLink>
            <div class="flex items-center gap-3">
              <span class="text-body/60 text-sm">Share:</span>
              <button class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-colors">
                <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                </svg>
              </button>
              <button class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-colors">
                <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M23.953 4.57a10 10 0 01-2.825.775 4.958 4.958 0 002.163-2.723c-.951.555-2.005.959-3.127 1.184a4.92 4.92 0 00-8.384 4.482C7.69 8.095 4.067 6.13 1.64 3.162a4.822 4.822 0 00-.666 2.475c0 1.71.87 3.213 2.188 4.096a4.904 4.904 0 01-2.228-.616v.06a4.923 4.923 0 003.946 4.827 4.996 4.996 0 01-2.212.085 4.936 4.936 0 004.604 3.417 9.867 9.867 0 01-6.102 2.105c-.39 0-.779-.023-1.17-.067a13.995 13.995 0 007.557 2.209c9.053 0 13.998-7.496 13.998-13.985 0-.21 0-.42-.015-.63A9.935 9.935 0 0024 4.59z"/>
                </svg>
              </button>
            </div>
          </div>
        </div>
        <div v-else-if="!loading" class="text-center py-20">
          <h3 class="text-xl font-display font-semibold text-navy mb-2">News article not found</h3>
          <p class="text-body/70">It might have been moved or deleted.</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useApi } from '@/composables/useApi'
import type { News } from '@/types'
import { useSEO, useArticleSchema, useBreadcrumbSchema } from '@/composables/useSEO'

const route = useRoute()
const { getNewsBySlug, loading, error } = useApi()

const news = ref<News | null>(null)

const formatDate = (dateString?: string) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
}

// Watch for news data and update SEO
watch(news, (newNews) => {
  if (newNews) {
    // SEO Configuration
    useSEO({
      title: newNews.title,
      description: newNews.excerpt || newNews.content?.substring(0, 160) || 'Read the latest news from St. Joseph Province, Bangladesh',
      url: `https://stjosephprovince.org/news/${newNews.slug}`,
      type: 'article',
      image: newNews.image || 'https://stjosephprovince.org/images/og-image.jpg',
      publishedTime: newNews.published_date || newNews.created_at,
      modifiedTime: newNews.created_at,
      author: newNews.author || 'St. Joseph Province, Bangladesh',
      section: 'News'
    })

    // Article Schema
    useArticleSchema({
      headline: newNews.title,
      description: newNews.excerpt || newNews.content?.substring(0, 160) || '',
      image: newNews.image || 'https://stjosephprovince.org/images/og-image.jpg',
      datePublished: newNews.published_date || newNews.created_at || new Date().toISOString(),
      dateModified: newNews.created_at,
      author: newNews.author,
      url: `https://stjosephprovince.org/news/${newNews.slug}`
    })

    // Breadcrumb Schema
    useBreadcrumbSchema([
      { name: 'Home', url: 'https://stjosephprovince.org/' },
      { name: 'News', url: 'https://stjosephprovince.org/news' },
      { name: newNews.title, url: `https://stjosephprovince.org/news/${newNews.slug}` }
    ])
  }
})

onMounted(async () => {
  const slug = route.params.slug as string
  if (slug) {
    news.value = await getNewsBySlug(slug)
  }
})
</script>
