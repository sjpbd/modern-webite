<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="Our Ministries"
      subtitle="Discover the various apostolates where Holy Cross Brothers serve across Bangladesh."
      image="https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?w=1920"
    />

    <!-- Category Filter -->
    <section class="py-6 bg-white border-b border-gold/20 sticky top-[72px] z-40 shadow-sm">
      <div class="container-custom">
        <div class="flex flex-wrap gap-3 justify-center">
          <button
            @click="selectedCategory = ''"
            class="px-5 py-2 rounded-full text-sm font-medium transition-all duration-300"
            :class="selectedCategory === '' ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
          >
            All Ministries
          </button>
          <button
            v-for="category in categories"
            :key="category.key"
            @click="selectedCategory = category.key"
            class="px-5 py-2 rounded-full text-sm font-medium transition-all duration-300"
            :class="selectedCategory === category.key ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
          >
            {{ category.label }}
          </button>
        </div>
      </div>
    </section>

    <!-- Ministries Grid -->
    <section class="py-16 md:py-24 bg-cream">
      <div class="container-custom">
        <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <SkeletonCard v-for="i in 6" :key="i" />
        </div>
        <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <TiltCard
            v-for="ministry in filteredMinistries"
            :key="ministry.id"
            :intensity="12"
            :scale="1.03"
          >
            <router-link
              :to="{ name: 'ministry-detail', params: { slug: ministry.slug } }"
              class="card-royal group block h-full"
            >
              <div class="relative h-56 overflow-hidden">
                <img
                  :src="ministry.image || ministryImages[ministry.category_slug || 'other']"
                  :alt="ministry.name"
                  class="w-full h-full object-cover transition-transform duration-500"
                />
                <div class="absolute inset-0 bg-gradient-to-t from-navy/70 via-navy/20 to-transparent"></div>
                <div class="absolute top-4 left-4">
                  <span class="px-3 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-xs font-medium rounded-full shadow-gold">
                    {{ ministry.category_display }}
                  </span>
                </div>
                
                <!-- Gold Corner Accents -->
                <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
                <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
              </div>
              <div class="p-6">
                <h3 class="font-display font-bold text-xl text-navy mb-3 group-hover:text-gold transition-colors">
                  {{ ministry.name }}
                </h3>
                <p class="text-body/70 text-sm mb-4 line-clamp-3">
                  {{ ministry.description }}
                </p>
                <div class="space-y-2">
                  <div v-if="ministry.location" class="flex items-center text-sm text-body/60">
                    <svg class="w-4 h-4 mr-2 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                    {{ ministry.location }}
                  </div>
                  <div v-if="ministry.contact_person" class="flex items-center text-sm text-body/60">
                    <svg class="w-4 h-4 mr-2 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                    </svg>
                    {{ ministry.contact_person }}
                  </div>
                  <div v-if="ministry.contact_phone" class="flex items-center text-sm text-body/60">
                    <svg class="w-4 h-4 mr-2 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                    </svg>
                    {{ ministry.contact_phone }}
                  </div>
                </div>
              </div>
            </router-link>
          </TiltCard>
        </div>

        <!-- Empty State -->
        <div v-if="filteredMinistries.length === 0" class="text-center py-16">
          <div class="w-20 h-20 mx-auto mb-6 bg-gold/10 rounded-full flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
          </div>
          <h3 class="text-xl font-display font-semibold text-navy mb-2">No ministries found</h3>
          <p class="text-body/70">Try selecting a different category.</p>
        </div>
      </div>
    </section>

    <!-- Map Section -->
    <section class="py-16 md:py-24 bg-white relative overflow-hidden">
      <!-- Decorative Top Border -->
      <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
      
      <div class="container-custom">
        <div class="text-center max-w-2xl mx-auto mb-12">
          <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
            Our Locations
          </span>
          <h2 class="section-title mb-4 relative inline-block">
            Ministry Map
            <span class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
          <p class="section-subtitle mx-auto">
            Explore where Holy Cross Brothers serve across Bangladesh.
          </p>
        </div>

        <div class="bg-cream rounded-2xl p-8 shadow-royal border border-gold/20">
          <div class="grid md:grid-cols-3 gap-8">
            <!-- District List -->
            <div class="md:col-span-1">
              <h3 class="font-display font-semibold text-lg text-navy mb-4 flex items-center gap-2">
                <span class="w-8 h-8 rounded-full bg-gold/20 flex items-center justify-center">
                  <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                  </svg>
                </span>
                Locations by District
              </h3>
              <div class="space-y-3">
                <div
                  v-for="(count, district) in districtCounts"
                  :key="district"
                  class="flex items-center justify-between p-3 bg-white rounded-lg shadow-sm border border-gold/10 hover:border-gold/30 transition-colors"
                >
                  <span class="text-navy font-medium">{{ district }}</span>
                  <span class="px-3 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-sm font-bold rounded-full">
                    {{ count }}
                  </span>
                </div>
              </div>
            </div>

            <!-- Map Placeholder -->
            <div class="md:col-span-2">
              <div class="h-full min-h-[400px] border border-gold/30 rounded-xl overflow-hidden shadow-inner">
                 <div id="ministry-map" class="w-full h-full z-10"></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, nextTick } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import TiltCard from '@/components/TiltCard.vue'
import SkeletonCard from '@/components/SkeletonCard.vue'
import type { Ministry } from '@/types'

const { getMinistries, getMinistryCategories, loading } = useApi()

const ministries = ref<Ministry[]>([])
const categories = ref<{key: string, label: string}[]>([])
const selectedCategory = ref('')

const ministryImages: Record<string, string> = {
  education: 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800',
  rehabilitation: 'https://images.unsplash.com/photo-1576765608535-5f04d1e3f289?w=800',
  formation: 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=800',
  social: 'https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=800',
  pastoral: 'https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=800',
  other: 'https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?w=800',
}

const filteredMinistries = computed(() => {
  if (!selectedCategory.value) return ministries.value
  return ministries.value.filter(m => m.category === selectedCategory.value)
})

const districtCounts = computed(() => {
  const counts: Record<string, number> = {}
  ministries.value.forEach(m => {
    const district = m.district || 'Other'
    counts[district] = (counts[district] || 0) + 1
  })
  return counts
})

onMounted(async () => {
  ministries.value = await getMinistries()
  categories.value = await getMinistryCategories()
  
  // Initialize Map
  await nextTick()
  initMap()
})

const initMap = () => {
  const mapContainer = document.getElementById('ministry-map')
  if (!mapContainer) return

  // Default to Bangladesh center
  const map = L.map('ministry-map').setView([23.8103, 90.4125], 7)

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map)

  // Fix icon issue
  delete (L.Icon.Default.prototype as any)._getIconUrl
  L.Icon.Default.mergeOptions({
    iconRetinaUrl: new URL('leaflet/dist/images/marker-icon-2x.png', import.meta.url).href,
    iconUrl: new URL('leaflet/dist/images/marker-icon.png', import.meta.url).href,
    shadowUrl: new URL('leaflet/dist/images/marker-shadow.png', import.meta.url).href,
  })

  // Add markers
  ministries.value.forEach(ministry => {
    if (ministry.latitude && ministry.longitude) {
      const popupContent = `
        <div class="p-2 min-w-[200px]">
          <h3 class="font-bold text-navy mb-1">${ministry.name}</h3>
          <p class="text-sm text-body/80 mb-2">${ministry.location || ''}</p>
          <a href="/ministries/${ministry.slug}" class="text-gold-dark text-sm font-medium hover:underline">View Details &rarr;</a>
        </div>
      `
      
      L.marker([Number(ministry.latitude), Number(ministry.longitude)])
        .addTo(map)
        .bindPopup(popupContent)
    }
  })
}
</script>
