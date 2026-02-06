<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="Members Directory"
      subtitle="Meet the Holy Cross Brothers serving in St. Joseph Province."
      image="https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=1920"
    />

    <!-- Search & Filter -->
    <section class="py-8 bg-white border-b border-gold/20 sticky top-[72px] z-40 shadow-sm">
      <div class="container-custom">
        <div class="flex flex-col md:flex-row gap-4 items-center justify-between">
          <!-- Search -->
          <div class="relative w-full md:w-96">
            <input
              v-model="searchQuery"
              type="text"
              placeholder="Search by name or ministry..."
              class="w-full pl-12 pr-4 py-3 rounded-xl border border-gold/30 focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all bg-cream"
            />
            <svg class="w-5 h-5 text-gold/60 absolute left-4 top-1/2 -translate-y-1/2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
            </svg>
          </div>

          <!-- Letter Filter -->
          <div class="flex flex-wrap gap-2 justify-center">
            <button
              @click="selectedLetter = ''"
              class="w-10 h-10 rounded-lg text-sm font-medium transition-all duration-300"
              :class="selectedLetter === '' ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
            >
              All
            </button>
            <button
              v-for="letter in availableLetters"
              :key="letter"
              @click="selectedLetter = letter"
              class="w-10 h-10 rounded-lg text-sm font-medium transition-all duration-300"
              :class="selectedLetter === letter ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
            >
              {{ letter }}
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- Members Grid -->
    <section class="py-16 md:py-24 bg-cream">
      <div class="container-custom">
        <!-- Results Count -->
        <div class="mb-6 flex items-center justify-between">
          <p class="text-body/70">
            Showing <span class="font-semibold text-navy">{{ paginatedBrothers.length }}</span> of 
            <span class="font-semibold text-navy">{{ filteredBrothers.length }}</span> brothers
          </p>
        </div>

        <!-- Grid -->
        <div class="grid sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          <div
            v-for="brother in paginatedBrothers"
            :key="brother.id"
            class="card-royal group"
          >
            <div class="relative h-64 overflow-hidden bg-gradient-to-br from-royal-blue/10 to-royal-blue/5">
              <img
                v-if="brother.image"
                :src="brother.image"
                :alt="brother.name"
                class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
              />
              <div v-else class="w-full h-full flex items-center justify-center">
                <div class="w-24 h-24 rounded-full bg-gradient-to-br from-gold/30 to-gold/10 flex items-center justify-center">
                  <svg class="w-12 h-12 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
              </div>
              
              <!-- Gold Corner Accents -->
              <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
              <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
              <div class="absolute bottom-0 left-0 w-8 h-8 border-b-2 border-l-2 border-gold/50 rounded-bl-lg"></div>
              <div class="absolute bottom-0 right-0 w-8 h-8 border-b-2 border-r-2 border-gold/50 rounded-br-lg"></div>
            </div>
            <div class="p-5">
              <h3 class="font-display font-bold text-lg text-navy mb-1 group-hover:text-gold transition-colors">
                {{ brother.name }}
              </h3>
              <p v-if="brother.current_ministry" class="text-sm text-body/70 mb-2">
                {{ brother.current_ministry }}
              </p>
              <p v-if="brother.location" class="text-sm text-body/60 flex items-center">
                <svg class="w-4 h-4 mr-1 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
                {{ brother.location }}
              </p>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="paginatedBrothers.length === 0" class="text-center py-16">
          <div class="w-20 h-20 mx-auto mb-6 bg-gold/10 rounded-full flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
          </div>
          <h3 class="text-xl font-display font-semibold text-navy mb-2">No members found</h3>
          <p class="text-body/70">Try a different search term or letter.</p>
        </div>

        <!-- Pagination -->
        <div v-if="totalPages > 1" class="mt-12 flex items-center justify-center gap-2">
          <!-- Previous Button -->
          <button
            @click="currentPage--"
            :disabled="currentPage === 1"
            class="w-10 h-10 rounded-lg flex items-center justify-center transition-all duration-300"
            :class="currentPage === 1 ? 'bg-cream text-body/40 cursor-not-allowed' : 'bg-cream text-navy hover:bg-gold hover:text-white border border-gold/30'"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
            </svg>
          </button>

          <!-- Page Numbers -->
          <template v-for="page in displayedPages" :key="page">
            <button
              v-if="page !== '...'"
              @click="currentPage = page as number"
              class="w-10 h-10 rounded-lg font-medium transition-all duration-300"
              :class="currentPage === page ? 'bg-gradient-to-r from-gold to-gold-dark text-white shadow-gold' : 'bg-cream text-navy hover:bg-gold/10 border border-gold/30'"
            >
              {{ page }}
            </button>
            <span v-else class="px-2 text-body/50">...</span>
          </template>

          <!-- Next Button -->
          <button
            @click="currentPage++"
            :disabled="currentPage === totalPages"
            class="w-10 h-10 rounded-lg flex items-center justify-center transition-all duration-300"
            :class="currentPage === totalPages ? 'bg-cream text-body/40 cursor-not-allowed' : 'bg-cream text-navy hover:bg-gold hover:text-white border border-gold/30'"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import type { Brother } from '@/types'

const { getBrothers } = useApi()

const allBrothers = ref<Brother[]>([])
const availableLetters = ref<string[]>([])
const searchQuery = ref('')
const selectedLetter = ref('')

// Pagination
const currentPage = ref(1)
const itemsPerPage = 12

const filteredBrothers = computed(() => {
  let brothers = allBrothers.value
  
  if (selectedLetter.value) {
    brothers = brothers.filter(b => b.first_letter === selectedLetter.value)
  }
  
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    brothers = brothers.filter(b => 
      b.name.toLowerCase().includes(query) ||
      b.current_ministry?.toLowerCase().includes(query) ||
      b.location?.toLowerCase().includes(query)
    )
  }
  
  return brothers
})

const totalPages = computed(() => Math.ceil(filteredBrothers.value.length / itemsPerPage))

const paginatedBrothers = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return filteredBrothers.value.slice(start, end)
})

const displayedPages = computed(() => {
  const pages: (number | string)[] = []
  const total = totalPages.value
  const current = currentPage.value
  
  if (total <= 7) {
    for (let i = 1; i <= total; i++) {
      pages.push(i)
    }
  } else {
    if (current <= 3) {
      pages.push(1, 2, 3, 4, '...', total)
    } else if (current >= total - 2) {
      pages.push(1, '...', total - 3, total - 2, total - 1, total)
    } else {
      pages.push(1, '...', current - 1, current, current + 1, '...', total)
    }
  }
  
  return pages
})

// Reset page when filters change
watch([searchQuery, selectedLetter], () => {
  currentPage.value = 1
})

onMounted(async () => {
  allBrothers.value = await getBrothers()
  
  // Extract unique first letters
  const letters = new Set(allBrothers.value.map(b => b.first_letter))
  availableLetters.value = Array.from(letters).sort()
})
</script>
