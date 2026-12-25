<template>
  <section class="below-fold-section py-20 md:py-32 bg-white relative overflow-hidden">
    <!-- Decorative Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-5" style="background-image: radial-gradient(circle at 2px 2px, #d4af37 1px, transparent 0); background-size: 40px 40px;"></div>

    <div class="container-custom relative z-10">
      <!-- Header -->
      <div class="text-center max-w-2xl mx-auto mb-16">
        <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
          Our Apostolates
        </span>
        <h2 class="section-title mb-4 relative inline-block">
          Our Ministries
          <span class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
        </h2>
        <p class="section-subtitle mx-auto">
          We serve in various apostolates across Bangladesh, touching lives through education, 
          rehabilitation, formation, and social work.
        </p>
      </div>

      <!-- Ministry Cards -->
      <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
        <SkeletonCard v-for="i in 3" :key="i" />
      </div>
      <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
        <RouterLink
          v-for="(ministry, index) in ministries"
          :key="ministry.id"
          :to="{ name: 'ministry-detail', params: { slug: ministry.slug } }"
          class="card-royal group cursor-pointer block"
          :class="`animate-fade-in-up animate-delay-${(index + 1) * 100}`"
        >
          <div class="relative h-56 overflow-hidden">
            <img
              :src="ministry.image || ministryImages[ministry.category]"
              :alt="ministry.name"
              loading="lazy"
              decoding="async"
              class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-navy/70 via-navy/20 to-transparent"></div>
            <div class="absolute top-4 left-4">
              <span class="inline-block px-3 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-xs font-medium rounded-full shadow-gold">
                {{ ministry.category_display }}
              </span>
            </div>
            
            <!-- Gold Corner Accents -->
            <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
            <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
          </div>
          <div class="p-6">
            <h3 class="font-display font-bold text-xl text-navy mb-2 group-hover:text-gold transition-colors">
              {{ ministry.name }}
            </h3>
            <p class="text-body/70 text-sm line-clamp-2 mb-4">
              {{ ministry.description }}
            </p>
            <div class="flex items-center text-sm text-body/60">
              <svg class="w-4 h-4 mr-2 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              {{ ministry.location || ministry.district || 'Bangladesh' }}
            </div>
          </div>
        </RouterLink>
      </div>

      <!-- View All Button -->
      <div class="text-center mt-12">
        <RouterLink to="/ministries" class="btn-outline">
          View All Ministries
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
          </svg>
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import SkeletonCard from '@/components/SkeletonCard.vue'
import type { Ministry } from '@/types'

const { getMinistries, loading } = useApi()

const ministries = ref<Ministry[]>([])

const ministryImages: Record<string, string> = {
  education: 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800',
  rehabilitation: 'https://images.unsplash.com/photo-1576765608535-5f04d1e3f289?w=800',
  formation: 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=800',
  social: 'https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=800',
  pastoral: 'https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=800',
  other: 'https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?w=800',
}

onMounted(async () => {
  const fetchedMinistries = await getMinistries()
  ministries.value = fetchedMinistries.slice(0, 6)
})
</script>
