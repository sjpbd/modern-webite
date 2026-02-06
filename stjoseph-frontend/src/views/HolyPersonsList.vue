<template>
  <div class="min-h-screen bg-gray-50 pb-16">
    <PageHeader 
      title="Holy Men & Women" 
      subtitle="Saints, Blessed, and Servants of God of the Congregation of Holy Cross"
      image="/images/holy-persons-bg.jpg"
    />
    
    <div class="container-custom">
      <div v-if="loading" class="flex justify-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-royal-blue"></div>
      </div>

      <div v-else class="space-y-16 mt-12">
        <div v-for="(group, key) in groupedPersons" :key="key" class="section-group">
          <!-- Section Title -->
          <div class="text-center mb-10">
            <h2 class="font-display font-bold text-3xl text-navy">{{ group.label }}</h2>
            <div class="w-24 h-1 bg-gold mx-auto mt-4 rounded-full"></div>
          </div>

          <!-- Grid -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <RouterLink 
              v-for="person in group.items" 
              :key="person.id"
              :to="{ name: 'holy-person-detail', params: { slug: person.slug }}"
              class="group bg-white rounded-xl shadow-royal overflow-hidden hover:shadow-royal-lg transition-all duration-300 transform hover:-translate-y-1"
            >
              <div class="aspect-[3/4] overflow-hidden relative">
                <img 
                  :src="person.image || '/images/placeholder-holy.svg'" 
                  :alt="person.name"
                  class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
                />
                <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent opacity-60 group-hover:opacity-80 transition-opacity"></div>
                <div class="absolute bottom-0 left-0 right-0 p-6 text-white">
                  <div class="text-gold font-medium text-sm mb-1 uppercase tracking-wider">{{ person.title }}</div>
                  <h3 class="font-display font-bold text-xl leading-tight">{{ person.name }}</h3>
                  <div class="mt-2 text-white/80 text-sm line-clamp-2" v-if="person.short_description">
                    {{ person.short_description }}
                  </div>
                </div>
              </div>
            </RouterLink>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import PageHeader from '@/components/PageHeader.vue'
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
