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
          <!-- Featured Image & Multi-Image Gallery -->
          <div v-if="allImages.length > 0" class="mb-10">
            <!-- Main Viewer -->
            <div class="bg-white p-2.5 sm:p-3 rounded-2xl shadow-royal border border-gold/20">
              <div
                class="relative aspect-[16/10] rounded-xl overflow-hidden bg-navy/5 group cursor-zoom-in"
                @click="openLightbox(activeImageIndex)"
              >
                <img
                  :src="allImages[activeImageIndex].url"
                  :alt="allImages[activeImageIndex].caption || news.title"
                  class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-[1.02]"
                />
                <div class="absolute inset-0 bg-gradient-to-t from-navy/55 via-transparent to-transparent pointer-events-none"></div>

                <!-- Photo Counter & Zoom Hint -->
                <div class="absolute top-3.5 right-3.5 flex items-center gap-2 z-10">
                  <span
                    v-if="allImages.length > 1"
                    class="px-3 py-1 rounded-full bg-navy/70 backdrop-blur-sm text-white text-xs font-medium border border-white/15"
                  >
                    {{ activeImageIndex + 1 }} / {{ allImages.length }}
                  </span>
                  <span class="w-8 h-8 rounded-full bg-navy/70 backdrop-blur-sm text-white flex items-center justify-center border border-white/15">
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0zM10 7v6m3-3H7" />
                    </svg>
                  </span>
                </div>

                <!-- Prev / Next Arrows (when 2+ images) -->
                <template v-if="allImages.length > 1">
                  <button
                    type="button"
                    @click.stop="prevImage"
                    aria-label="Previous image"
                    class="absolute left-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-navy/60 backdrop-blur-sm text-white hover:bg-gold transition-colors flex items-center justify-center border border-white/20 z-10"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
                    </svg>
                  </button>
                  <button
                    type="button"
                    @click.stop="nextImage"
                    aria-label="Next image"
                    class="absolute right-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-navy/60 backdrop-blur-sm text-white hover:bg-gold transition-colors flex items-center justify-center border border-white/20 z-10"
                  >
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                    </svg>
                  </button>
                </template>

                <!-- Caption Overlay -->
                <div
                  v-if="allImages[activeImageIndex].caption"
                  class="absolute bottom-3.5 left-4 right-4 z-10"
                >
                  <p class="text-sm text-white/95 font-medium drop-shadow">
                    {{ allImages[activeImageIndex].caption }}
                  </p>
                </div>
              </div>
            </div>

            <!-- Thumbnail Strip (when 2+ images) -->
            <div v-if="allImages.length > 1" class="mt-4 grid grid-cols-4 sm:grid-cols-6 gap-2.5">
              <button
                v-for="(img, idx) in allImages"
                :key="img.url + idx"
                type="button"
                @click="activeImageIndex = idx"
                class="relative aspect-[16/10] rounded-xl overflow-hidden border-2 transition-all duration-200"
                :class="activeImageIndex === idx ? 'border-gold shadow-gold ring-2 ring-gold/30' : 'border-transparent opacity-70 hover:opacity-100'"
              >
                <img
                  :src="img.url"
                  :alt="img.caption || `${news.title} photo ${idx + 1}`"
                  loading="lazy"
                  decoding="async"
                  class="w-full h-full object-cover"
                />
              </button>
            </div>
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

    <!-- Fullscreen Lightbox Modal -->
    <Teleport to="body">
      <div
        v-if="lightboxOpen && allImages.length > 0"
        class="fixed inset-0 z-[200] bg-navy/95 backdrop-blur-md flex flex-col items-center justify-center p-4 sm:p-8"
        @click="closeLightbox"
      >
        <button
          type="button"
          @click="closeLightbox"
          aria-label="Close gallery"
          class="absolute top-5 right-5 w-11 h-11 rounded-full bg-white/10 hover:bg-gold text-white flex items-center justify-center transition-colors"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>

        <div class="relative max-w-5xl w-full flex items-center justify-center" @click.stop>
          <button
            v-if="allImages.length > 1"
            type="button"
            @click="prevImage"
            aria-label="Previous image"
            class="mr-3 w-11 h-11 rounded-full bg-white/10 hover:bg-gold text-white flex items-center justify-center transition-colors shrink-0"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
            </svg>
          </button>

          <div class="flex flex-col items-center max-h-[82vh]">
            <img
              :src="allImages[activeImageIndex].url"
              :alt="allImages[activeImageIndex].caption || news?.title"
              class="max-h-[75vh] w-auto max-w-full rounded-xl shadow-2xl object-contain"
            />
            <p v-if="allImages[activeImageIndex].caption" class="mt-3 text-white/90 text-sm text-center">
              {{ allImages[activeImageIndex].caption }}
            </p>
            <p v-if="allImages.length > 1" class="mt-1 text-gold text-xs font-medium">
              {{ activeImageIndex + 1 }} of {{ allImages.length }}
            </p>
          </div>

          <button
            v-if="allImages.length > 1"
            type="button"
            @click="nextImage"
            aria-label="Next image"
            class="ml-3 w-11 h-11 rounded-full bg-white/10 hover:bg-gold text-white flex items-center justify-center transition-colors shrink-0"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useApi } from '@/composables/useApi'
import type { News } from '@/types'
import { useSEO, useArticleSchema, useBreadcrumbSchema } from '@/composables/useSEO'

const route = useRoute()
const { getNewsBySlug, loading, error } = useApi()

const news = ref<News | null>(null)
const activeImageIndex = ref(0)
const lightboxOpen = ref(false)

const allImages = computed(() => {
  if (!news.value) return []
  const items: { url: string; caption?: string }[] = []
  if (news.value.image) {
    items.push({ url: news.value.image })
  }
  if (news.value.gallery_images?.length) {
    for (const img of news.value.gallery_images) {
      if (img.image_url && !items.some((existing) => existing.url === img.image_url)) {
        items.push({ url: img.image_url, caption: img.caption })
      }
    }
  }
  return items
})

const nextImage = () => {
  if (allImages.value.length <= 1) return
  activeImageIndex.value = (activeImageIndex.value + 1) % allImages.value.length
}

const prevImage = () => {
  if (allImages.value.length <= 1) return
  activeImageIndex.value = (activeImageIndex.value - 1 + allImages.value.length) % allImages.value.length
}

const openLightbox = (index: number) => {
  activeImageIndex.value = index
  lightboxOpen.value = true
}

const closeLightbox = () => {
  lightboxOpen.value = false
}

const handleKeydown = (e: KeyboardEvent) => {
  if (!lightboxOpen.value) return
  if (e.key === 'Escape') closeLightbox()
  if (e.key === 'ArrowRight') nextImage()
  if (e.key === 'ArrowLeft') prevImage()
}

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
  window.addEventListener('keydown', handleKeydown)
  const slug = route.params.slug as string
  if (slug) {
    news.value = await getNewsBySlug(slug)
    activeImageIndex.value = 0
  }
})

onUnmounted(() => {
  window.removeEventListener('keydown', handleKeydown)
})
</script>
