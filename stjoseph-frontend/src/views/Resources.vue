<template>
  <div class="min-h-screen bg-background">
    <!-- Page Header -->
    <PageHeader
      title="Digital Resources"
      subtitle="Access our latest publications, news notes, and official documents."
      image="https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=1920"
    />

    <!-- Featured Digital Magazine Section -->
    <!-- Featured Digital Magazine Section -->
    <section v-if="loading" class="py-16 md:py-24 bg-gradient-to-b from-white to-cream relative overflow-hidden">
      <div class="container-custom relative z-10">
        <div class="flex flex-col lg:flex-row gap-12 items-center">
          <div class="w-full lg:w-1/3">
            <div class="skeleton aspect-[3/4] rounded-lg shadow-2xl"></div>
          </div>
          <div class="flex-1 space-y-6">
            <div class="skeleton h-6 w-32 rounded-full"></div>
            <div class="skeleton h-12 w-3/4 rounded-lg"></div>
            <div class="skeleton h-24 w-full rounded-xl"></div>
            <div class="flex gap-4 pt-4">
              <div class="skeleton h-14 w-48 rounded-full"></div>
              <div class="skeleton h-14 w-48 rounded-full"></div>
            </div>
          </div>
        </div>
      </div>
    </section>
    <section v-else-if="latestMagazine" class="py-16 md:py-24 bg-gradient-to-b from-white to-cream relative overflow-hidden">
      <!-- Decorative Background -->
      <div class="absolute top-0 right-0 w-1/3 h-full bg-gold/5 rounded-l-full blur-3xl -z-0"></div>
      
      <div class="container-custom relative z-10">
        <div class="flex items-center gap-3 mb-8">
          <span class="w-12 h-1 bg-gold rounded-full"></span>
          <h2 class="text-3xl md:text-4xl font-display font-bold text-navy">Digital News Note</h2>
        </div>

        <div class="flex flex-col lg:flex-row gap-12 items-center">
          <!-- magazine 3D effect card -->
          <div class="w-full lg:w-1/3 perspective-1000 group">
            <div 
              @click="openFlipbook(latestMagazine!)"
              class="relative aspect-[3/4] bg-white rounded-lg shadow-2xl overflow-hidden transform duration-500 group-hover:rotate-y-12 group-hover:scale-105 border border-gold/20 cursor-pointer"
            >
              <img 
                :src="latestMagazine.thumbnail || 'https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=800'" 
                :alt="latestMagazine.title" 
                class="w-full h-full object-cover"
              />
              <div class="absolute inset-0 bg-gradient-to-t from-navy/60 to-transparent flex items-end p-6 opacity-0 group-hover:opacity-100 transition-opacity">
                <button 
                  class="w-full py-3 bg-gold text-white font-bold rounded-lg shadow-lg flex items-center justify-center gap-2"
                >
                  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                  </svg>
                  Read Online
                </button>
              </div>
            </div>
          </div>

          <!-- magazine Info -->
          <div class="flex-1 space-y-6">
            <div class="inline-block px-4 py-1 bg-gold/10 text-gold-dark rounded-full text-sm font-bold uppercase tracking-widest border border-gold/20">
              Latest Edition
            </div>
            <h3 class="text-3xl md:text-5xl font-display font-bold text-navy leading-tight">
              {{ latestMagazine.title }}
            </h3>
            <p class="text-body/70 text-lg md:text-xl leading-relaxed max-w-2xl">
              {{ latestMagazine.description || 'Dive into our latest publication featuring the vibrant life and mission of St. Joseph Province. Discover stories of faith, service, and excellence.' }}
            </p>
            
            <div class="flex flex-wrap gap-4 pt-4">
              <button 
                @click="openFlipbook(latestMagazine)"
                class="px-8 py-4 bg-navy text-white font-bold rounded-full shadow-royal hover:bg-gold transition-all transform hover:-translate-y-1 flex items-center gap-2"
              >
                <i class="ti-book mr-2"></i>
                Visual Flipbook View
              </button>
              <button 
                @click="handleDownload(latestMagazine)"
                class="px-8 py-4 bg-white text-navy font-bold rounded-full border-2 border-navy hover:bg-navy/5 transition-all transform hover:-translate-y-1 flex items-center gap-2"
              >
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                </svg>
                PDF Download ({{ latestMagazine.file_size || 'N/A' }})
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Mobile Filter Toggle (FAB) -->
    <button
      @click="isFilterOpen = !isFilterOpen"
      class="fixed bottom-6 right-6 w-14 h-14 bg-gradient-to-r from-gold to-gold-dark text-white rounded-full shadow-2xl z-50 flex items-center justify-center md:hidden transition-transform active:scale-95"
    >
      <svg v-if="!isFilterOpen" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z" />
      </svg>
      <svg v-else class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
      </svg>
    </button>

    <!-- Category Filter (Sticky) -->
    <section 
      :class="[
        'py-4 md:py-6 bg-white/90 backdrop-blur-md border-y border-gold/10 sticky top-[56px] xl:top-[64px] z-40 shadow-sm transition-all duration-300',
        isFilterOpen ? 'block' : 'hidden md:block'
      ]"
    >
      <div class="container-custom">
        <div class="flex md:flex-wrap gap-3 md:justify-center overflow-x-auto no-scrollbar pb-2 md:pb-0">
          <button
            @click="selectedCategory = ''; isFilterOpen = false"
            class="px-6 py-2.5 rounded-full text-sm font-bold transition-all duration-300 flex-shrink-0"
            :class="selectedCategory === '' ? 'bg-gold text-white shadow-gold shadow-md md:scale-105' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
          >
            All Archive
          </button>
          <button
            v-for="category in categories"
            :key="category.key"
            @click="selectedCategory = category.key; isFilterOpen = false"
            class="px-6 py-2.5 rounded-full text-sm font-bold transition-all duration-300 flex-shrink-0"
            :class="selectedCategory === category.key ? 'bg-gold text-white shadow-gold shadow-md md:scale-105' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
          >
            {{ category.label }}
          </button>
        </div>
      </div>
    </section>

    <!-- Resources Grid -->
    <section class="py-16 md:py-24 bg-cream/30">
      <div class="container-custom">
        <!-- Section Title for Grid -->
        <div class="mb-12 text-center" v-if="selectedCategory">
           <h2 class="text-2xl font-display font-bold text-navy uppercase tracking-widest flex items-center justify-center gap-4">
             <span class="w-8 h-px bg-gold/50"></span>
             {{ getCategoryLabel(selectedCategory) }}
             <span class="w-8 h-px bg-gold/50"></span>
           </h2>
        </div>

        <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-10">
          <SkeletonCard v-for="i in 6" :key="i" />
        </div>
        <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div
            v-for="resource in filteredResources"
            :key="resource.id"
            class="group bg-white rounded-2xl overflow-hidden shadow-card hover:shadow-royal transition-[box-shadow,border-color,transform] duration-300 border border-gold/15 hover:border-gold/35 flex flex-col"
          >
            <!-- Card Thumbnail -->
            <div 
              @click="isFlipbookCategory(resource.category) ? openFlipbook(resource) : handleDownload(resource)"
              class="relative h-60 overflow-hidden bg-navy cursor-pointer"
            >
              <img
                v-if="resource.thumbnail"
                :src="resource.thumbnail"
                :alt="resource.title"
                loading="lazy"
                decoding="async"
                class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
              />
              <div v-else class="w-full h-full flex flex-col items-center justify-center bg-gradient-to-br from-navy via-royal-blue-dark to-navy relative overflow-hidden p-6 text-center">
                <div class="absolute inset-0 opacity-10 pointer-events-none" style="background-image: radial-gradient(circle at 2px 2px, #d4af37 1px, transparent 0); background-size: 22px 22px;"></div>
                <div class="absolute -bottom-6 -right-4 text-gold/10 text-8xl font-serif select-none pointer-events-none leading-none">✝</div>
                <div class="w-14 h-14 rounded-2xl bg-gold/15 border border-gold/30 flex items-center justify-center mb-3 relative z-10">
                  <svg class="w-7 h-7 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                  </svg>
                </div>
                <p class="text-xs uppercase tracking-[0.2em] text-gold/90 font-semibold relative z-10">
                  {{ isFlipbookCategory(resource.category) ? 'Digital Publication' : 'Official Document' }}
                </p>
              </div>

              <!-- Category Badge -->
              <div v-if="resource.category_display || resource.category" class="absolute top-4 left-4 z-10">
                <span class="px-3 py-1 bg-white/95 text-gold-dark text-xs font-bold rounded-lg shadow-sm border border-gold/20">
                  {{ resource.category_display || getCategoryLabel(resource.category) }}
                </span>
              </div>
              
              <!-- Hover Overlay -->
              <div class="absolute inset-0 bg-navy/50 opacity-0 group-hover:opacity-100 transition-opacity duration-200 flex items-center justify-center gap-4 z-20">
                <button 
                  v-if="isFlipbookCategory(resource.category)"
                  @click.stop="openFlipbook(resource)" 
                  class="w-12 h-12 bg-gold text-white rounded-full flex items-center justify-center shadow-lg transform scale-90 group-hover:scale-100 transition-transform duration-200"
                  title="Read Online"
                >
                  <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                  </svg>
                </button>
                <button 
                  @click.stop="handleDownload(resource)"
                  class="w-12 h-12 bg-white text-navy rounded-full flex items-center justify-center shadow-lg transform scale-90 group-hover:scale-100 transition-transform duration-200"
                  :title="isFlipbookCategory(resource.category) ? 'Download PDF' : 'View / Download'"
                >
                  <svg v-if="!isFlipbookCategory(resource.category)" class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 21h7a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v11m1 5l4-4m0 0l4 4m-4-4v12" />
                  </svg>
                  <svg v-else class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                  </svg>
                </button>
              </div>
            </div>

            <!-- Card Body -->
            <div class="p-6 sm:p-7 flex-1 flex flex-col justify-between">
              <div>
                <h3 class="font-display font-bold text-xl text-navy mb-2 group-hover:text-gold transition-colors line-clamp-2">
                  {{ resource.title }}
                </h3>
                <p
                  v-if="resource.description && resource.description.trim().toLowerCase() !== resource.title.trim().toLowerCase()"
                  class="text-body/65 text-sm mb-5 line-clamp-2"
                >
                  {{ resource.description }}
                </p>
              </div>
              
              <div class="flex items-center justify-between pt-5 mt-4 border-t border-gold/15">
                <div class="flex items-center gap-2">
                   <div class="w-8 h-8 rounded-full bg-gold/10 flex items-center justify-center">
                     <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                     </svg>
                   </div>
                   <span class="text-xs font-bold text-navy/50 uppercase tracking-tight">
                     {{ formatDate(resource.created_at) }}
                   </span>
                </div>
                <span class="px-2.5 py-1 rounded-md bg-gold/10 text-gold-dark text-xs font-bold">
                  {{ resource.file_size || 'PDF' }}
                </span>
              </div>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="filteredResources.length === 0" class="text-center py-20 px-6 bg-white rounded-3xl shadow-sm border border-gold/10 mt-12">
          <div class="w-24 h-24 mx-auto mb-8 bg-gold/5 rounded-full flex items-center justify-center">
            <svg class="w-12 h-12 text-gold/20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
            </svg>
          </div>
          <h3 class="text-2xl font-display font-bold text-navy mb-3">No resources found</h3>
          <p class="text-body/60 max-w-md mx-auto">We couldn't find any documents in this category. Please check back later or try another category.</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import SkeletonCard from '@/components/SkeletonCard.vue'
import { useSEO, useBreadcrumbSchema } from '@/composables/useSEO'
import type { Resource } from '@/types'

// External library types (DearFlip)
declare const DFLIP: any;
declare const $: any;

const { getResources, getResourceCategories, trackDownload, loading } = useApi()

// SEO Optimization
useSEO({
  title: 'Digital Resources & News Notes',
  description: 'Access the official publications, news notes, magazines, and documents of St. Joseph Province, Bangladesh.',
  url: 'https://stjosephprovince.org/resources',
  type: 'website'
})

useBreadcrumbSchema([
  { name: 'Home', url: 'https://stjosephprovince.org/' },
  { name: 'Resources', url: 'https://stjosephprovince.org/resources' }
])

const resources = ref<Resource[]>([])
const categories = ref<{key: string, label: string}[]>([])
const selectedCategory = ref('')
const isFilterOpen = ref(false)

// Compute latest magazine for featured section
const latestMagazine = computed(() => {
  const magazines = resources.value.filter(r => r.category === 'magazines')
  return magazines.length > 0 ? magazines[0] : null
})

const filteredResources = computed(() => {
  if (!selectedCategory.value) return resources.value
  return resources.value.filter(r => r.category === selectedCategory.value)
})

const getCategoryLabel = (key: string) => {
  const cat = categories.value.find(c => c.key === key)
  return cat ? cat.label : 'Resources'
}

const isFlipbookCategory = (category: string) => {
  return ['magazines', 'newsnotes', 'publications'].includes(category)
}

const openFlipbook = (resource: Resource) => {
  if (!resource.file_url) return
  
  // Use a more robust hidden button approach for compatibility with newer DFlip versions
  const win = window as any;
  if (typeof win.DFLIP !== 'undefined' || (typeof $ !== 'undefined' && $.fn.dfFlipbook)) {
    try {
      // Create a temporary hidden button
      const btn = document.createElement('button');
      btn.className = '_df_button';
      btn.style.display = 'none';
      btn.setAttribute('source', resource.file_url);
      btn.setAttribute('is3D', 'true');
      btn.setAttribute('webgl', 'true');
      btn.setAttribute('hard', 'cover');
      btn.setAttribute('has3DShadow', 'true');
      document.body.appendChild(btn);

      // Re-parse books so DearFlip picks up the new button
      if (win.DFLIP && win.DFLIP.parseBooks) {
        win.DFLIP.parseBooks();
      }

      // Trigger the click to open the lightbox
      btn.click();

      // Clean up after a delay
      setTimeout(() => {
        if (document.body.contains(btn)) {
          document.body.removeChild(btn);
        }
      }, 2000);
    } catch (e) {
      console.error('Error triggering flipbook:', e);
      window.open(resource.file_url, '_blank');
    }
  } else {
    // Fallback if library not loaded
    window.open(resource.file_url, '_blank')
  }
}

const handleDownload = async (resource: Resource) => {
  if (!resource.file_url) return
  
  const link = document.createElement('a')
  link.href = resource.file_url
  link.download = resource.title || 'download'
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)

  const newCount = await trackDownload(resource.id)
  if (newCount !== null) {
    resource.download_count = newCount
  }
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
  resources.value = await getResources()
  categories.value = await getResourceCategories()
})
</script>

<style scoped>
.perspective-1000 {
  perspective: 1000px;
}

.rotate-y-12 {
  transform: rotateY(-15deg);
}

.group:hover .rotate-y-12 {
  transform: rotateY(0deg);
}

.animate-fade-in-up {
  animation: fadeInUp 0.8s ease-out forwards;
  opacity: 0;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-delay-100 { animation-delay: 0.1s; }
.animate-delay-200 { animation-delay: 0.2s; }
.animate-delay-300 { animation-delay: 0.3s; }
.animate-delay-400 { animation-delay: 0.4s; }
.animate-delay-500 { animation-delay: 0.5s; }
</style>


