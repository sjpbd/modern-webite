<template>
  <div class="min-h-screen bg-gray-50 pt-24 pb-16">
    <div v-if="loading" class="container-custom py-12">
      <div class="flex flex-col lg:flex-row gap-12 animate-pulse">
        <div class="flex-1 space-y-8">
           <div class="skeleton h-12 w-3/4"></div>
           <div class="skeleton h-1 w-20 rounded-full"></div>
           <div class="bg-white rounded-2xl p-8 space-y-6">
             <div class="skeleton h-24 w-full rounded-xl"></div>
             <div class="space-y-3">
               <div class="skeleton h-4 w-full"></div>
               <div class="skeleton h-4 w-full"></div>
               <div class="skeleton h-4 w-5/6"></div>
             </div>
           </div>
        </div>
        <div class="lg:w-96 space-y-6">
           <div class="skeleton aspect-[3/4] w-full rounded-2xl"></div>
           <div class="bg-white rounded-xl p-6 space-y-4">
             <div class="skeleton h-4 w-full"></div>
             <div class="skeleton h-4 w-full"></div>
             <div class="skeleton h-4 w-full"></div>
           </div>
        </div>
      </div>
    </div>

    <div v-else-if="person" class="container-custom">
      <!-- Breadcrumb -->
      <nav class="flex mb-8 text-sm text-gray-500">
        <RouterLink to="/" class="hover:text-royal-blue">Home</RouterLink>
        <span class="mx-2">/</span>
        <RouterLink to="/holy-ones" class="hover:text-royal-blue">Holy Persons</RouterLink>
        <span class="mx-2">/</span>
        <span class="text-gray-800 font-medium">{{ person.name }}</span>
      </nav>

      <div class="bg-white rounded-2xl shadow-royal overflow-hidden">
        <!-- Wiki-style Layout -->
        <div class="flex flex-col lg:flex-row">
          
          <!-- Content Left (Bio) -->
          <div class="flex-1 p-8 lg:p-12">
            <h1 class="font-display font-bold text-3xl lg:text-4xl text-navy mb-2">
              <span class="text-gold text-2xl block mb-1 font-sans font-medium uppercase tracking-wide">{{ getTitleDisplay(person.title) }}</span>
              {{ person.name }}
            </h1>
            
            <div class="h-1 w-20 bg-gold rounded-full mb-8"></div>

            <div class="prose prose-lg max-w-none text-body">
              <!-- Quote Block -->
              <blockquote v-if="person.quote" class="p-6 bg-gold/5 border-l-4 border-gold rounded-r-lg italic mb-8">
                "{{ person.quote }}"
              </blockquote>

              <div class="whitespace-pre-wrap" v-html="person.biography"></div>
            </div>
          </div>

          <!-- Sidebar Right (Facts) -->
          <div class="lg:w-96 bg-gray-50 border-l border-gray-100 p-6 lg:p-8">
            <div class="sticky top-28">
              <div class="bg-white rounded-xl shadow-md overflow-hidden border border-gray-100 mb-6">
                <div class="aspect-[3/4] relative bg-gray-200">
                  <img 
                    :src="person.image || '/images/placeholder-holy.svg'" 
                    :alt="person.name"
                    class="w-full h-full object-cover"
                  />
                </div>
                <div class="p-4 text-center bg-navy text-white">
                  <h3 class="font-bold text-lg text-white mb-1">{{ person.name }}</h3>
                  <p class="text-sm text-white/80 uppercase tracking-wide font-medium">{{ getTitleDisplay(person.title) }}</p>
                </div>
              </div>

              <div class="bg-white rounded-xl shadow-sm border border-gray-100 p-5 space-y-4">
                <h3 class="font-bold text-navy border-b border-gray-100 pb-2 mb-2">Biographical Data</h3>
                
                <div v-if="person.birth_date || person.birth_place" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Born</div>
                  <div class="text-sm">
                    <span v-if="person.birth_date">{{ formatDate(person.birth_date) }}</span>
                    <span v-if="person.birth_date && person.birth_place"><br></span>
                    <span v-if="person.birth_place">{{ person.birth_place }}</span>
                  </div>
                </div>

                <div v-if="person.death_date || person.death_place" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Died</div>
                  <div class="text-sm">
                    <span v-if="person.death_date">{{ formatDate(person.death_date) }}</span>
                    <span v-if="person.death_date && person.death_place"><br></span>
                    <span v-if="person.death_place">{{ person.death_place }}</span>
                  </div>
                </div>

                <div v-if="person.feast_day" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Feast Day</div>
                  <div class="text-sm font-medium text-royal-blue">{{ person.feast_day }}</div>
                </div>

                <div v-if="person.beatification_date" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Beatified</div>
                  <div class="text-sm">{{ formatDate(person.beatification_date) }}</div>
                </div>

                 <div v-if="person.canonization_date" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Canonized</div>
                  <div class="text-sm">{{ formatDate(person.canonization_date) }}</div>
                </div>

                <div v-if="person.patronage" class="fact-item">
                  <div class="text-xs text-gray-500 uppercase font-bold tracking-wider mb-1">Patronage</div>
                  <div class="text-sm">{{ person.patronage }}</div>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
    
    <div v-else class="text-center py-20">
      <h2 class="text-2xl font-bold text-navy">Person not found</h2>
      <RouterLink to="/holy-ones" class="text-gold hover:text-gold-dark mt-4 inline-block">Back to List</RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useApi } from '@/composables/useApi'

const route = useRoute()
const { getHolyPersonBySlug } = useApi()
const person = ref<any>(null)
const loading = ref(true)

const fetchPerson = async () => {
    loading.value = true
    try {
        const slug = route.params.slug as string
        person.value = await getHolyPersonBySlug(slug)
    } catch (error) {
        console.error('Error fetching person:', error)
    } finally {
        loading.value = false
    }
}

onMounted(fetchPerson)

watch(() => route.params.slug, fetchPerson)

const formatDate = (dateString: string) => {
    if (!dateString) return ''
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    })
}

const getTitleDisplay = (code: string) => {
    const titles: Record<string, string> = {
        'saint': 'Saint',
        'blessed': 'Blessed',
        'venerable': 'Venerable',
        'servant': 'Servant of God'
    }
    return titles[code] || code
}
</script>
