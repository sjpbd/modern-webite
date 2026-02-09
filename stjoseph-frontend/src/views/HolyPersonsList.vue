<template>
  <div class="min-h-screen bg-cream pb-16 pt-[76px]">
    <PageHeader 
      title="Holy Men & Women" 
      subtitle="Saints, Blessed, and Servants of God of the Congregation of Holy Cross"
      image="https://images.unsplash.com/photo-1544427928-c49cdfebf194?w=1920"
    />
    
    <div class="container-custom">
      <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mt-12">
        <SkeletonCard v-for="i in 6" :key="i" />
      </div>

      <div v-else class="space-y-20 mt-12">
        <div v-for="(group, key, groupIndex) in (groupedPersons as Record<string, any>)" :key="key" class="section-group">
          <!-- Section Title -->
          <ScrollReveal :delay="groupIndex * 0.1">
            <div class="text-center mb-12">
              <span class="text-gold font-bold text-sm uppercase tracking-widest mb-2 block">Our Heritage</span>
              <h2 class="font-display font-bold text-4xl text-navy">{{ group.label }}</h2>
              <div class="w-24 h-1.5 bg-gradient-to-r from-gold to-gold-dark mx-auto mt-4 rounded-full"></div>
            </div>
          </ScrollReveal>

          <!-- Grid -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-10">
            <ScrollReveal 
              v-for="(person, pIndex) in group.items" 
              :key="person.id"
              :delay="pIndex * 0.1"
            >
              <TiltCard :intensity="10" :scale="1.02">
                <RouterLink 
                  :to="{ name: 'holy-person-detail', params: { slug: person.slug }}"
                  class="group relative bg-white rounded-2xl shadow-royal overflow-hidden hover:shadow-gold transition-all duration-500 block h-full"
                >
                  <!-- Image Container -->
                  <div class="aspect-[3/4] overflow-hidden relative">
                    <img 
                      :src="person.image || 'https://images.unsplash.com/photo-1544427928-c49cdfebf194?w=800'" 
                      :alt="person.name"
                      class="w-full h-full object-cover transition-transform duration-700"
                    />
                    <!-- Gradient Overlay -->
                    <div class="absolute inset-0 bg-gradient-to-t from-navy via-navy/20 to-transparent opacity-60 group-hover:opacity-80 transition-opacity duration-500"></div>
                    
                    <!-- Bottom Info -->
                    <div class="absolute bottom-0 left-0 right-0 p-8 z-10 translate-y-2 group-hover:translate-y-0 transition-transform duration-500">
                      <div class="text-gold-light font-bold text-xs mb-2 uppercase tracking-widest">{{ person.title }}</div>
                      <h3 class="font-display font-bold text-2xl leading-tight text-white mb-3">{{ person.name }}</h3>
                      <div class="text-white/80 text-sm line-clamp-2 max-h-0 group-hover:max-h-20 transition-all duration-500 overflow-hidden" v-if="person.short_description">
                        {{ person.short_description }}
                      </div>
                    </div>
                  </div>

                  <!-- Decorative corner -->
                  <div class="absolute top-4 right-4 w-10 h-10 border-t-2 border-r-2 border-gold/30 rounded-tr-lg opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                </RouterLink>
              </TiltCard>
            </ScrollReveal>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import PageHeader from '@/components/PageHeader.vue'
import SkeletonCard from '@/components/SkeletonCard.vue'
import ScrollReveal from '@/components/ScrollReveal.vue'
import TiltCard from '@/components/TiltCard.vue'
import { useApi } from '@/composables/useApi'

const { getHolyPersonsGrouped } = useApi()
const groupedPersons = ref<any>({})
const loading = ref(true)

onMounted(async () => {
  try {
    groupedPersons.value = await getHolyPersonsGrouped()
  } catch (error) {
    console.error('Error fetching holy persons:', error)
  } finally {
    loading.value = false
  }
})
</script>
