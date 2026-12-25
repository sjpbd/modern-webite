<template>
  <div class="min-h-screen bg-cream pb-16">
    <PageHeader 
      title="Holy Men & Women" 
      subtitle="Saints, Blessed, and Servants of God of the Congregation of Holy Cross"
      image="https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1920"
    />
    
    <div class="container-custom">
      <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mt-12">
        <SkeletonCard v-for="i in 6" :key="i" />
      </div>

      <div v-else class="space-y-20 mt-12">
        <div v-for="(group, key, groupIndex) in (groupedPersons as Record<string, any>)" :key="key" class="section-group">
          <!-- Section Title -->
          <ScrollReveal :delay="groupIndex * 0.08">
            <div class="text-center mb-12">
              <span class="text-gold font-bold text-sm uppercase tracking-widest mb-2 block">Our Heritage</span>
              <h2 class="font-display font-bold text-4xl text-navy">{{ group.label }}</h2>
              <div class="w-24 h-1.5 bg-gradient-to-r from-gold to-gold-dark mx-auto mt-4 rounded-full"></div>
            </div>
          </ScrollReveal>

          <!-- Grid -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 lg:gap-10">
            <ScrollReveal 
              v-for="(person, pIndex) in group.items" 
              :key="person.id"
              :delay="(pIndex % 3) * 0.08"
            >
              <RouterLink 
                :to="{ name: 'holy-person-detail', params: { slug: person.slug }}"
                class="group relative bg-white rounded-2xl shadow-royal overflow-hidden hover:shadow-gold hover:-translate-y-1.5 transition-[transform,box-shadow] duration-300 block h-full cursor-pointer"
              >
                <!-- Image Container -->
                <div class="aspect-[3/4] overflow-hidden relative bg-navy/10">
                  <img 
                    v-if="person.image && !failedImages[person.id]"
                    :src="person.image" 
                    :alt="person.name"
                    loading="lazy"
                    decoding="async"
                    @error="failedImages[person.id] = true"
                    class="w-full h-full object-cover object-top transition-transform duration-500 group-hover:scale-105"
                  />
                  <div v-else class="w-full h-full flex items-center justify-center bg-gradient-to-br from-navy via-royal-blue-dark to-navy">
                    <span class="text-gold/40 text-5xl font-serif">✝</span>
                  </div>

                  <!-- Gradient Overlay -->
                  <div class="absolute inset-0 bg-gradient-to-t from-navy via-navy/25 to-transparent opacity-75 group-hover:opacity-90 transition-opacity duration-300 pointer-events-none"></div>
                  
                  <!-- Bottom Info -->
                  <div class="absolute bottom-0 left-0 right-0 p-7 z-10 pointer-events-none">
                    <div class="text-gold-light font-bold text-xs mb-1.5 uppercase tracking-widest">{{ person.title }}</div>
                    <h3 class="font-display font-bold text-2xl leading-tight text-white mb-2">{{ person.name }}</h3>
                    <p v-if="person.short_description" class="text-white/80 text-sm line-clamp-2">
                      {{ person.short_description }}
                    </p>
                  </div>
                </div>
              </RouterLink>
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
import { useApi } from '@/composables/useApi'

const { getHolyPersonsGrouped } = useApi()
const groupedPersons = ref<any>({})
const failedImages = ref<Record<number, boolean>>({})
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
