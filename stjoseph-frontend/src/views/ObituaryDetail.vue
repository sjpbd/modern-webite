<template>
  <div class="min-h-screen bg-gray-50 pt-24 pb-16">
    <div v-if="loading" class="container-custom py-12">
      <div class="grid lg:grid-cols-12 gap-8 items-start animate-pulse">
        <div class="lg:col-span-8 space-y-8">
          <div class="skeleton h-12 w-3/4 mb-4"></div>
          <div class="skeleton h-6 w-1/4 mb-10"></div>
          <div class="bg-white rounded-2xl p-8 space-y-6 shadow-sm">
            <div class="skeleton h-24 w-full rounded-xl"></div>
            <div class="skeleton h-4 w-full"></div>
            <div class="skeleton h-4 w-full"></div>
            <div class="skeleton h-4 w-5/6"></div>
          </div>
        </div>
        <div class="lg:col-span-4 space-y-6">
          <div class="skeleton aspect-[3/4] w-full rounded-2xl"></div>
          <div class="bg-white rounded-2xl p-6 space-y-4">
            <div class="skeleton h-6 w-1/2"></div>
            <div class="skeleton h-10 w-full"></div>
            <div class="skeleton h-10 w-full"></div>
          </div>
        </div>
      </div>
    </div>

    <div v-else-if="obituary" class="container-custom">
      <!-- Breadcrumbs -->
      <nav class="flex items-center mb-8 text-sm text-gray-500 whitespace-nowrap overflow-hidden">
        <RouterLink to="/" class="hover:text-gold transition-colors flex-shrink-0">Home</RouterLink>
        <span class="mx-2 flex-shrink-0">/</span>
        <RouterLink to="/obituaries" class="hover:text-gold transition-colors flex-shrink-0">In Memoriam</RouterLink>
        <span class="mx-2 flex-shrink-0">/</span>
        <span class="text-navy font-medium truncate">
          {{ obituary.name.startsWith('Br.') ? obituary.name : 'Br. ' + obituary.name }}
        </span>
      </nav>

      <main class="bg-white rounded-2xl shadow-royal overflow-hidden border border-gold/10">
        <div class="flex flex-col lg:flex-row">
          
          <!-- Content Left: Biography -->
          <div class="flex-1 p-8 lg:p-12 order-2 lg:order-1">
            <div class="mb-8">
              <h1 class="font-display font-bold text-3xl lg:text-4xl text-navy mb-2">
                {{ obituary.name.startsWith('Br.') ? obituary.name : 'Br. ' + obituary.name }}
              </h1>
              <div class="h-1 w-20 bg-gradient-to-r from-gold to-gold-light rounded-full mb-4"></div>
              <p class="text-xl text-gold-dark font-medium italic">
                Rest in Peace
              </p>
            </div>

            <div class="prose prose-lg max-w-none">
              <!-- Quote Block -->
              <blockquote v-if="obituary.quote" class="p-6 bg-gold/5 border-l-4 border-gold rounded-r-xl italic mb-10 text-body/90">
                "{{ obituary.quote }}"
              </blockquote>

              <div class="text-body leading-relaxed space-y-6 whitespace-pre-wrap">
                {{ obituary.biography }}
              </div>
            </div>

            <!-- Prayer Footer -->
            <div class="mt-12 pt-8 border-t border-gray-100 text-center">
              <p class="text-gold-dark italic text-lg mb-2">
                Eternal rest grant unto him, O Lord.
              </p>
              <div class="flex items-center justify-center gap-4 text-gold/30">
                <div class="h-px w-12 bg-current"></div>
                <span class="text-2xl">✝</span>
                <div class="h-px w-12 bg-current"></div>
              </div>
            </div>
          </div>

          <!-- Sidebar Right: Facts & Image -->
          <aside class="lg:w-96 bg-gray-50 border-l border-gray-100 p-6 lg:p-10 order-1 lg:order-2">
            <div class="sticky top-28">
              <!-- Portrait Card -->
              <div class="bg-white rounded-2xl shadow-xl overflow-hidden border border-gold/20 mb-8">
                <div class="aspect-[3/4] relative bg-cream/30">
                  <img 
                    v-if="obituary.image"
                    :src="obituary.image" 
                    :alt="obituary.name"
                    class="w-full h-full object-cover"
                  />
                  <div v-else class="w-full h-full flex flex-col items-center justify-center p-8 text-center">
                    <div class="w-20 h-20 rounded-full bg-gold/10 flex items-center justify-center mb-4">
                      <svg class="w-10 h-10 text-gold/40" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                      </svg>
                    </div>
                    <span class="text-xs text-gold/60 uppercase tracking-widest font-bold">In Loving Memory</span>
                  </div>
                  <div class="absolute inset-0 ring-1 ring-inset ring-black/5"></div>
                </div>
                <div class="p-6 text-center bg-navy text-white">
                  <h3 class="font-display font-bold text-xl mb-1 text-white">{{ obituary.name.startsWith('Br.') ? obituary.name : 'Br. ' + obituary.name }}</h3>
                  <div class="flex items-center justify-center gap-2 text-gold-light/80 text-sm font-medium">
                    <span>{{ getYear(obituary.date_of_birth) }}</span>
                    <span class="text-gold/30">—</span>
                    <span>{{ getYear(obituary.date_of_death) }}</span>
                  </div>
                </div>
              </div>

              <!-- Important Milestones -->
              <div class="bg-white rounded-2xl shadow-sm border border-gold/10 p-6 space-y-6">
                <h3 class="font-display font-bold text-navy border-b border-gray-100 pb-3 mb-2 flex items-center gap-2">
                  <span class="text-gold">✝</span>
                  Biographical Data
                </h3>
                
                <div v-if="obituary.date_of_birth" class="space-y-1">
                  <label class="text-[10px] text-gray-400 uppercase font-black tracking-[0.1em]">Born</label>
                  <p class="text-sm font-medium text-navy">{{ formatDate(obituary.date_of_birth) }}</p>
                </div>

                <div v-if="obituary.date_of_profession" class="space-y-1">
                  <label class="text-[10px] text-gray-400 uppercase font-black tracking-[0.1em]">Religious Profession</label>
                  <p class="text-sm font-medium text-navy">{{ formatDate(obituary.date_of_profession) }}</p>
                </div>

                <div v-if="obituary.date_of_death" class="space-y-1">
                  <label class="text-[10px] text-gray-400 uppercase font-black tracking-[0.1em]">Home to God</label>
                  <p class="text-sm font-medium text-navy">{{ formatDate(obituary.date_of_death) }}</p>
                </div>

                <div v-if="obituary.years_of_service" class="pt-4 border-t border-gray-50 flex items-center justify-between">
                  <label class="text-[10px] text-gray-400 uppercase font-black tracking-[0.1em]">Years of Service</label>
                  <span class="px-3 py-1 bg-gold/10 text-gold-dark rounded-full text-sm font-bold">{{ obituary.years_of_service }}</span>
                </div>
              </div>

              <!-- Actions -->
              <RouterLink 
                to="/obituaries" 
                class="mt-8 flex items-center justify-center w-full py-4 bg-white border border-gray-200 text-body font-medium rounded-xl hover:bg-gold/5 hover:border-gold/30 hover:text-gold-dark transition-all shadow-sm"
              >
                <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                </svg>
                Back to Memorials
              </RouterLink>
            </div>
          </aside>

        </div>
      </main>
    </div>

    <div v-else class="text-center py-20 px-4">
      <div class="w-20 h-20 bg-gold/5 rounded-full flex items-center justify-center mx-auto mb-6">
        <svg class="w-10 h-10 text-gold/40" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
        </svg>
      </div>
      <h2 class="text-3xl font-display font-bold text-navy mb-4">Record not found</h2>
      <p class="text-body/70 mb-8 max-w-sm mx-auto">The memorial record you are looking for might have been moved or doesn't exist.</p>
      <RouterLink to="/obituaries" class="btn-primary">View All Memorials</RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useApi } from '@/composables/useApi'
import type { Obituary } from '@/types'

const route = useRoute()
const { getObituary, loading } = useApi()
const obituary = ref<Obituary | null>(null)

const fetchObituary = async () => {
    const id = route.params.id as string
    if (id) {
        obituary.value = await getObituary(id)
    }
}

onMounted(fetchObituary)

watch(() => route.params.id, fetchObituary)

const formatDate = (dateString?: string) => {
    if (!dateString) return ''
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    })
}

const getYear = (dateString?: string) => {
    if (!dateString) return '?'
    return new Date(dateString).getFullYear()
}
</script>

<style scoped>
.prose {
  color: #475569; /* text-slate-600 */
}
</style>
