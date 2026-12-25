<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="Our Ministries"
      subtitle="Discover the various apostolates where Holy Cross Brothers serve across Bangladesh."
      image="https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1920"
    />

    <!-- Category Filter -->
    <section class="py-6 bg-white border-b border-gold/20 sticky top-[56px] xl:top-[64px] z-40 shadow-sm">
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
    <section class="below-fold-section py-16 md:py-24 bg-white relative overflow-hidden">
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

        <div class="bg-cream rounded-2xl p-5 sm:p-8 shadow-royal border border-gold/20">
          <div class="grid md:grid-cols-12 gap-6 lg:gap-8 items-stretch">
            <!-- District List -->
            <div class="md:col-span-4 flex flex-col">
              <div class="flex items-center justify-between mb-3">
                <h3 class="font-display font-semibold text-lg text-navy flex items-center gap-2">
                  <span class="w-8 h-8 rounded-full bg-gold/20 flex items-center justify-center shrink-0">
                    <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                  </span>
                  Locations by District
                </h3>
                <button
                  v-if="selectedDistrict"
                  @click="resetMapView"
                  class="text-xs font-semibold text-gold-dark hover:underline"
                >
                  Show All
                </button>
              </div>

              <p v-if="sortedDistricts.length > 0" class="text-xs text-body/60 mb-3">
                {{ ministries.length }} ministries across {{ sortedDistricts.length }} districts — click a district to zoom.
              </p>

              <div v-if="sortedDistricts.length > 0" class="space-y-2 max-h-[380px] md:max-h-[510px] overflow-y-auto pr-1.5">
                <button
                  v-for="[district, count] in sortedDistricts"
                  :key="district"
                  type="button"
                  @click="focusDistrict(district)"
                  class="w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl border transition-[background-color,border-color,box-shadow] duration-200 text-left"
                  :class="selectedDistrict === district ? 'bg-navy text-white border-navy shadow-sm' : 'bg-white text-navy border-gold/15 hover:border-gold/50 hover:bg-gold/5'"
                >
                  <span class="font-medium text-sm truncate pr-2">{{ district }}</span>
                  <span
                    class="px-2.5 py-0.5 text-xs font-bold rounded-full shrink-0"
                    :class="selectedDistrict === district ? 'bg-gold text-white' : 'bg-gold/15 text-gold-dark'"
                  >
                    {{ count }}
                  </span>
                </button>
              </div>

              <div v-else class="flex-1 flex flex-col items-center justify-center text-center p-6 bg-white/70 rounded-xl border border-dashed border-gold/30 min-h-[200px]">
                <svg class="w-8 h-8 text-gold/70 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 20l-5.447-2.724A1 1 0 013 16.382V5.618a1 1 0 011.447-.894L9 7m0 13l6-3m-6 3V7m6 10l4.553 2.276A1 1 0 0021 18.382V7.618a1 1 0 00-.553-.894L15 4m0 13V4m0 0L9 7" />
                </svg>
                <p class="text-sm font-medium text-navy mb-1">No district locations yet</p>
                <p class="text-xs text-body/60">Ministry locations will appear here once added.</p>
              </div>
            </div>

            <!-- Map Container -->
            <div class="md:col-span-8 flex flex-col">
              <div class="relative h-[420px] sm:h-[500px] lg:h-[580px] border border-gold/30 rounded-xl overflow-hidden shadow-md bg-navy/5">
                <!-- Map / Satellite Style Switcher -->
                <div class="absolute top-3 right-3 z-[400] inline-flex bg-white/95 backdrop-blur-sm rounded-lg shadow-md border border-gold/25 p-1">
                  <button
                    type="button"
                    @click="setMapStyle('roadmap')"
                    class="px-3 py-1 text-xs font-semibold rounded-md transition-colors"
                    :class="mapStyle === 'roadmap' ? 'bg-navy text-white' : 'text-navy hover:bg-gold/10'"
                  >
                    Map
                  </button>
                  <button
                    type="button"
                    @click="setMapStyle('satellite')"
                    class="px-3 py-1 text-xs font-semibold rounded-md transition-colors"
                    :class="mapStyle === 'satellite' ? 'bg-navy text-white' : 'text-navy hover:bg-gold/10'"
                  >
                    Satellite
                  </button>
                </div>

                <div id="ministry-map" class="w-full h-full z-10"></div>
              </div>
              <p class="text-xs text-body/50 mt-2 text-right">
                Focused on Bangladesh · Click any pin for details or use Map / Satellite view.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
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
const selectedDistrict = ref('')
const mapStyle = ref<'roadmap' | 'satellite'>('roadmap')
let mapInstance: L.Map | null = null
let activeTileLayer: L.TileLayer | null = null
const BANGLADESH_CENTER: [number, number] = [23.75, 90.35]
const BANGLADESH_ZOOM = 7
const BANGLADESH_BOUNDS: L.LatLngBoundsExpression = [
  [18.5, 86.0],
  [28.5, 94.5],
]

const ministryImages: Record<string, string> = {
  education: 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800',
  rehabilitation: 'https://images.unsplash.com/photo-1576765608535-5f04d1e3f289?w=800',
  formation: 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=800',
  social: 'https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=800',
  pastoral: 'https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=800',
  other: 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=800',
}

const filteredMinistries = computed(() => {
  if (!selectedCategory.value) return ministries.value
  return ministries.value.filter(
    m => m.category_slug === selectedCategory.value || String(m.category) === selectedCategory.value
  )
})

const sortedDistricts = computed(() => {
  const counts: Record<string, number> = {}
  ministries.value.forEach(m => {
    const district = m.district || 'Other'
    counts[district] = (counts[district] || 0) + 1
  })
  return Object.entries(counts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
})

onMounted(async () => {
  ministries.value = await getMinistries()
  categories.value = await getMinistryCategories()
  
  // Initialize Map
  await nextTick()
  initMap()
})

onUnmounted(() => {
  mapInstance?.remove()
  mapInstance = null
})

const resetMapView = () => {
  selectedDistrict.value = ''
  if (mapInstance) {
    mapInstance.setView(BANGLADESH_CENTER, BANGLADESH_ZOOM, { animate: true })
  }
}

const focusDistrict = (district: string) => {
  selectedDistrict.value = district
  if (!mapInstance) return

  const coords = ministries.value
    .filter(m => (m.district || 'Other') === district && m.latitude && m.longitude)
    .map(m => [Number(m.latitude), Number(m.longitude)] as [number, number])

  if (coords.length === 1) {
    mapInstance.setView(coords[0], 11, { animate: true })
  } else if (coords.length > 1) {
    mapInstance.fitBounds(L.latLngBounds(coords), { padding: [40, 40], maxZoom: 12 })
  }
}

const createCustomPinIcon = () => {
  return L.divIcon({
    className: 'sjp-map-pin',
    html: `<svg width="30" height="38" viewBox="0 0 30 38" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M15 0C6.716 0 0 6.716 0 15C0 25.5 15 38 15 38C15 38 30 25.5 30 15C30 6.716 23.284 0 15 0Z" fill="#0f172a"/>
      <path d="M15 1.5C22.456 1.5 28.5 7.544 28.5 15C28.5 23.85 17.5 34.4 15 36.6C12.5 34.4 1.5 23.85 1.5 15C1.5 7.544 7.544 1.5 15 1.5Z" stroke="#d4af37" stroke-width="2"/>
      <circle cx="15" cy="14" r="5" fill="#d4af37"/>
    </svg>`,
    iconSize: [30, 38],
    iconAnchor: [15, 38],
    popupAnchor: [0, -34],
  })
}

const createTileLayer = (style: 'roadmap' | 'satellite') => {
  const lyrs = style === 'satellite' ? 'y' : 'm'
  return L.tileLayer(`https://{s}.google.com/vt/lyrs=${lyrs}&x={x}&y={y}&z={z}`, {
    subdomains: ['mt0', 'mt1', 'mt2', 'mt3'],
    maxZoom: 19,
    attribution: '&copy; Google Maps',
  })
}

const setMapStyle = (style: 'roadmap' | 'satellite') => {
  if (mapStyle.value === style || !mapInstance) return
  mapStyle.value = style
  if (activeTileLayer) {
    mapInstance.removeLayer(activeTileLayer)
  }
  activeTileLayer = createTileLayer(style).addTo(mapInstance)
}

const initMap = () => {
  const mapContainer = document.getElementById('ministry-map')
  if (!mapContainer) return

  if (mapInstance) {
    mapInstance.remove()
    mapInstance = null
  }

  // Focus squarely on Bangladesh and disable scrollWheelZoom so page scrolling is never hijacked
  const map = L.map('ministry-map', {
    scrollWheelZoom: false,
    minZoom: 6,
    maxBounds: BANGLADESH_BOUNDS,
    maxBoundsViscosity: 0.85,
  }).setView(BANGLADESH_CENTER, BANGLADESH_ZOOM)
  mapInstance = map

  activeTileLayer = createTileLayer(mapStyle.value).addTo(map)

  const pinIcon = createCustomPinIcon()
  const supportsHover =
    typeof window !== 'undefined' &&
    window.matchMedia('(hover: hover) and (pointer: fine)').matches

  const escapeHtml = (value: string) =>
    value
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;')

  // Add markers and fit bounds when markers exist
  const markerCoords: [number, number][] = []
  ministries.value.forEach(ministry => {
    if (ministry.latitude && ministry.longitude) {
      const latLng: [number, number] = [Number(ministry.latitude), Number(ministry.longitude)]
      markerCoords.push(latLng)

      const safeName = escapeHtml(ministry.name || '')
      const safeLocation = escapeHtml(ministry.location || ministry.district || '')
      const safeCategory = escapeHtml(ministry.category_display || '')
      const safeImage = ministry.image ? escapeHtml(ministry.image) : ''

      const imageBlock = safeImage
        ? `<div style="width:100%;height:96px;border-radius:8px;overflow:hidden;margin-bottom:8px;background:#f1f5f9;">
             <img src="${safeImage}" alt="${safeName}" style="width:100%;height:100%;object-fit:cover;display:block;" />
           </div>`
        : ''

      const categoryBadge = safeCategory
        ? `<span style="display:inline-block;padding:2px 8px;border-radius:9999px;background:#fef3c7;color:#92400e;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:0.04em;margin-bottom:5px;">${safeCategory}</span>`
        : ''

      const popupContent = `
        <div style="width: 230px; max-width: 72vw; font-family: inherit;">
          ${imageBlock}
          ${categoryBadge}
          <h3 style="font-weight:700;color:#0f172a;font-size:14px;line-height:1.3;margin:0 0 4px 0;">${safeName}</h3>
          ${safeLocation ? `<p style="font-size:12px;color:#475569;margin:0 0 8px 0;">${safeLocation}</p>` : ''}
          <a href="/ministries/${encodeURIComponent(ministry.slug)}" style="display:inline-block;color:#b8941f;font-size:12px;font-weight:700;text-decoration:none;">View Details &rarr;</a>
        </div>
      `

      const marker = L.marker(latLng, { icon: pinIcon })
        .addTo(map)
        .bindPopup(popupContent, {
          autoPan: true,
          autoPanPaddingTopLeft: L.point(20, 70),
          autoPanPaddingBottomRight: L.point(20, 20),
        })

      // Show responsive hover preview card on desktop (hover-capable) devices
      if (supportsHover) {
        const tooltipContent = `
          <div style="width: 210px; font-family: inherit; white-space: normal;">
            ${imageBlock}
            ${categoryBadge}
            <div style="font-weight:700;color:#0f172a;font-size:13px;line-height:1.3;margin-bottom:2px;">${safeName}</div>
            ${safeLocation ? `<div style="font-size:11px;color:#64748b;margin-bottom:4px;">${safeLocation}</div>` : ''}
            <div style="font-size:10px;color:#b8941f;font-weight:600;">Click pin for details</div>
          </div>
        `
        marker.bindTooltip(tooltipContent, {
          direction: 'top',
          offset: L.point(0, -38),
          opacity: 1,
          className: 'sjp-map-tooltip',
        })
        marker.on('mouseover', () => {
          const tooltip = marker.getTooltip()
          if (!tooltip) return
          const pt = map.latLngToContainerPoint(latLng)
          const nearTop = pt.y < 230
          tooltip.options.direction = nearTop ? 'bottom' : 'top'
          tooltip.options.offset = nearTop ? L.point(0, 8) : L.point(0, -38)
          tooltip.update()
        })
        marker.on('click', () => {
          marker.closeTooltip()
        })
      }
    }
  })

  if (markerCoords.length > 0) {
    map.fitBounds(L.latLngBounds(markerCoords), { padding: [40, 40], maxZoom: 11 })
  }
}
</script>

<style>
.sjp-map-tooltip {
  background: #ffffff;
  border: 1px solid rgba(212, 175, 55, 0.35);
  border-radius: 12px;
  padding: 10px;
  box-shadow: 0 12px 28px rgba(15, 23, 42, 0.18);
}

.sjp-map-tooltip::before {
  display: none;
}
</style>
