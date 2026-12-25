<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="In Memoriam"
      subtitle="Remembering our beloved brothers who have gone before us in faith."
      image="https://images.unsplash.com/photo-1489101960932-eb71762e6bc8?auto=format&fit=crop&q=80&w=1920"
      objectPosition="object-[center_25%]"
    />

    <!-- Memorial Section -->
    <section class="py-16 md:py-24 bg-cream relative overflow-hidden">
      <!-- Decorative Elements -->
      <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
      
      <div class="container-custom relative z-10">
        <!-- Intro -->
        <div class="max-w-4xl mx-auto text-center mb-16">
          <div class="w-20 h-20 mx-auto mb-6 rounded-full bg-gold/20 flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
            </svg>
          </div>
          <h2 class="section-title mb-4 relative block mx-auto text-center md:whitespace-nowrap max-w-max">
            Eternal Rest Grant Unto Them, O Lord
            <span class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
          <p class="text-body/80 leading-relaxed mx-auto max-w-3xl">
            We remember with gratitude the brothers who have dedicated their lives to the service 
            of God and His people through the Congregation of Holy Cross. Their legacy lives on 
            in the lives they touched and the communities they served.
          </p>
        </div>

        <!-- Obituaries Grid -->
        <div v-if="loading" class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <SkeletonCard v-for="i in 6" :key="i" />
        </div>
        <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <TiltCard
            v-for="obituary in obituaries"
            :key="obituary.id"
            :intensity="10"
            :scale="1.03"
          >
            <RouterLink
              :to="`/obituaries/${obituary.id}`"
              class="card-royal group block h-full"
            >
              <div class="relative aspect-[4/5] overflow-hidden bg-gradient-to-br from-royal-blue/10 to-gold/10">
                <div
                  v-if="obituary.image && !loadedImages[obituary.id] && !failedImages[obituary.id]"
                  class="absolute inset-0 skeleton"
                ></div>
                <img
                  v-if="obituary.image && !failedImages[obituary.id]"
                  :src="obituary.image"
                  :alt="obituary.name"
                  loading="lazy"
                  decoding="async"
                  @load="loadedImages[obituary.id] = true"
                  @error="failedImages[obituary.id] = true"
                  class="w-full h-full object-cover object-top transition-all duration-500 group-hover:scale-[1.03]"
                  :class="loadedImages[obituary.id] ? 'opacity-100' : 'opacity-0'"
                />
                <div v-else class="w-full h-full flex items-center justify-center">
                  <div class="text-center">
                    <div class="w-24 h-24 mx-auto mb-4 rounded-full bg-gradient-to-br from-gold/30 to-gold/10 flex items-center justify-center">
                      <svg class="w-12 h-12 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                      </svg>
                    </div>
                    <p class="text-gold font-display font-semibold">Rest in Peace</p>
                  </div>
                </div>
                <div class="absolute inset-0 bg-gradient-to-t from-navy/80 via-navy/15 to-transparent pointer-events-none"></div>
                
                <!-- Gold Corner Accents -->
                <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg"></div>
                <div class="absolute top-0 right-0 w-8 h-8 border-t-2 border-r-2 border-gold/50 rounded-tr-lg"></div>
                
                <div class="absolute bottom-4 left-4 right-4 text-left">
                  <h3 class="font-display font-bold text-xl text-white mb-1">
                    {{ obituary.name.startsWith('Br.') ? obituary.name : 'Br. ' + obituary.name }}
                  </h3>
                  <p class="text-white/80 text-sm">
                    {{ formatDate(obituary.date_of_birth) }} - {{ formatDate(obituary.date_of_death) }}
                  </p>
                </div>
              </div>
              <div class="p-6 text-left">
                <div class="flex items-center gap-4 mb-4">
                  <div v-if="obituary.years_of_service" class="flex items-center text-sm text-body/70 bg-gold/10 px-3 py-1 rounded-full">
                    <svg class="w-4 h-4 mr-1 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    {{ obituary.years_of_service }} Years of Service
                  </div>
                </div>
                <p class="text-body/70 text-sm line-clamp-4 mb-4">
                  {{ obituary.biography }}
                </p>
                <div v-if="obituary.quote" class="border-l-4 border-gold pl-4 py-2 bg-gold/5 rounded-r-lg">
                  <p class="text-body/80 text-sm italic">
                    "{{ obituary.quote }}"
                  </p>
                </div>
                <div class="mt-4 pt-4 border-t border-gray-50 flex items-center text-xs font-bold text-gold uppercase tracking-widest group-hover:text-gold-dark transition-colors">
                  Read Full Biography
                  <svg class="w-3 h-3 ml-1 transform group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
                  </svg>
                </div>
              </div>
            </RouterLink>
          </TiltCard>
        </div>

        <!-- Empty State -->
        <div v-if="obituaries.length === 0" class="text-center py-16">
          <div class="w-20 h-20 mx-auto mb-6 bg-gold/10 rounded-full flex items-center justify-center">
            <svg class="w-10 h-10 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
            </svg>
          </div>
          <h3 class="text-xl font-display font-semibold text-navy mb-2">No obituaries found</h3>
          <p class="text-body/70">There are no obituaries to display at this time.</p>
        </div>
      </div>
    </section>

    <!-- Prayer Section -->
    <section class="below-fold-section py-16 md:py-24 bg-navy relative overflow-hidden">
      <!-- Background Pattern -->
      <div class="absolute inset-0 opacity-10 pointer-events-none">
        <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] rounded-full" style="background: radial-gradient(circle, rgba(212,175,55,0.4) 0%, transparent 70%);"></div>
      </div>
      
      <!-- Gold Top Border -->
      <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
      
      <div class="container-custom relative z-10">
        <div class="max-w-3xl mx-auto text-center">
          <!-- Gold Line Accent -->
          <div class="w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mx-auto mb-8"></div>
          
          <h2 class="text-3xl md:text-4xl font-accent font-bold text-white mb-8">
            A Prayer for Our Departed Brothers
          </h2>
          <div class="bg-white/5 backdrop-blur-sm rounded-2xl p-8 md:p-12 border border-gold/20">
            <p class="text-lg md:text-xl text-white/90 leading-relaxed italic mb-6">
              "Eternal rest grant unto them, O Lord, and let perpetual light shine upon them. 
              May the souls of the faithful departed, through the mercy of God, rest in peace. Amen."
            </p>
            <div class="flex items-center justify-center gap-4">
              <div class="w-16 h-px bg-gradient-to-r from-transparent to-gold"></div>
              <span class="text-gold text-2xl">✝</span>
              <div class="w-16 h-px bg-gradient-to-l from-transparent to-gold"></div>
            </div>
            <p class="text-gold/60 mt-4">
              - Traditional Catholic Prayer
            </p>
          </div>
        </div>
      </div>
      
      <!-- Gold Bottom Border -->
      <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import TiltCard from '@/components/TiltCard.vue'
import SkeletonCard from '@/components/SkeletonCard.vue'
import type { Obituary } from '@/types'

const { getObituaries, loading } = useApi()

const obituaries = ref<Obituary[]>([])
const loadedImages = ref<Record<number, boolean>>({})
const failedImages = ref<Record<number, boolean>>({})

const formatDate = (dateString?: string) => {
  if (!dateString) return 'Unknown'
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

onMounted(async () => {
  obituaries.value = await getObituaries()
})
</script>
