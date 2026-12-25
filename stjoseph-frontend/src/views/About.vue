<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import ScrollReveal from '@/components/ScrollReveal.vue'
import type { TeamMember, HistoryEvent, AboutPageData } from '@/types'
import { useSEO, useBreadcrumbSchema } from '@/composables/useSEO'

const { getTeamMembers, getHistoryEvents, getAboutPageConfig } = useApi()

const teamMembers = ref<TeamMember[]>([])
const historyEvents = ref<HistoryEvent[]>([])
const aboutConfig = ref<AboutPageData | null>(null)
const img1Failed = ref(false)
const img2Failed = ref(false)

// SEO Configuration
useSEO({
  title: 'About Us',
  description: 'Learn about St. Joseph Province of the Congregation of Holy Cross in Bangladesh. Our mission, vision, history since 1853, and the dedicated brothers who lead our educational and social ministries.',
  url: 'https://stjosephprovince.org/about',
  type: 'website'
})

// Breadcrumb Schema
useBreadcrumbSchema([
  { name: 'Home', url: 'https://stjosephprovince.org/' },
  { name: 'About Us', url: 'https://stjosephprovince.org/about' }
])

onMounted(async () => {
  const [team, history, about] = await Promise.all([
    getTeamMembers(),
    getHistoryEvents(),
    getAboutPageConfig()
  ])
  teamMembers.value = team
  historyEvents.value = history
  aboutConfig.value = about
})
</script>

<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="About Us"
      subtitle="Learn about our history, mission, and the people who make St. Joseph Province what it is today."
      image="https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=1920"
    />

    <!-- Mission & Vision -->
    <section class="py-20 md:py-32 bg-cream relative overflow-hidden">
      <!-- Decorative Elements -->
      <div class="absolute top-0 right-0 w-64 h-64 bg-gold/5 rounded-full -translate-y-1/2 translate-x-1/2"></div>
      <div class="absolute bottom-0 left-0 w-48 h-48 bg-royal-blue/5 rounded-full translate-y-1/2 -translate-x-1/2"></div>
      
      <div class="container-custom relative z-10">
        <div class="grid lg:grid-cols-2 gap-12 lg:gap-20 items-center">
          <ScrollReveal>
            <div>
              <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
                Our Purpose
              </span>
              <h2 class="section-title mb-6 relative">
                Mission & Vision
                <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
              </h2>
              <div class="space-y-6 text-body/80 leading-relaxed">
                <div class="bg-white rounded-xl p-6 shadow-card border-l-4 border-gold group hover:shadow-royal transition-all duration-300">
                  <h3 class="font-display font-bold text-navy mb-2 flex items-center gap-2 group-hover:text-gold">
                    <span class="w-8 h-8 rounded-full bg-gold/20 flex items-center justify-center">
                      <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
                      </svg>
                    </span>
                    {{ aboutConfig?.mission_title || 'Our Mission' }}
                  </h3>
                  <p>{{ aboutConfig?.mission_text || 'To be a community of faith, service, and education, following the vision of Blessed Basil Moreau, founder of the Congregation of Holy Cross. We are dedicated to educating hearts and minds, serving the poor and marginalized, and building God\'s kingdom in Bangladesh and beyond.' }}</p>
                </div>
                
                <div class="bg-white rounded-xl p-6 shadow-card border-l-4 border-royal-blue group hover:shadow-royal transition-all duration-300">
                  <h3 class="font-display font-bold text-navy mb-2 flex items-center gap-2 group-hover:text-royal-blue">
                    <span class="w-8 h-8 rounded-full bg-royal-blue/20 flex items-center justify-center">
                      <svg class="w-4 h-4 text-royal-blue" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                      </svg>
                    </span>
                    {{ aboutConfig?.vision_title || 'Our Vision' }}
                  </h3>
                  <p>{{ aboutConfig?.vision_text || 'To be a beacon of hope and transformation, forming men and women of competence, conscience, and compassion who will make a positive difference in society. We strive to be a community that witnesses to the love of God through our educational, pastoral, and social ministries.' }}</p>
                </div>
                
                <div class="bg-gradient-to-r from-gold/10 to-gold/5 rounded-xl p-6 border border-gold/20 group hover:bg-gold/10 transition-colors duration-300">
                  <h3 class="font-display font-bold text-navy mb-2 flex items-center gap-2">
                    <span class="w-8 h-8 rounded-full bg-gold/30 flex items-center justify-center">
                      <svg class="w-4 h-4 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                      </svg>
                    </span>
                    {{ aboutConfig?.values_title || 'Our Values' }}
                  </h3>
                  <p>{{ aboutConfig?.values_text || 'Faith, Excellence, Service, Community, and Justice. These values guide everything we do, from the classroom to the parish, from the rehabilitation center to the remote villages where we serve.' }}</p>
                </div>
              </div>
            </div>
          </ScrollReveal>
          <ScrollReveal :delay="0.2">
            <div class="space-y-5">
              <!-- Main Landscape Heritage Painting (Full Width, Uncropped) -->
              <figure class="bg-white p-2.5 rounded-2xl shadow-royal border border-gold/20 group">
                <div class="relative rounded-xl overflow-hidden bg-navy/5 aspect-[16/10]">
                  <img
                    v-if="!img1Failed"
                    :src="aboutConfig?.image1_url || 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=800'"
                    alt="Blessed Basil Moreau and Fr. Jacques Dujarié"
                    loading="lazy"
                    decoding="async"
                    @error="img1Failed = true"
                    class="w-full h-full object-cover object-center transition-transform duration-500 group-hover:scale-[1.02]"
                  />
                  <div v-else class="w-full h-full flex items-center justify-center bg-gradient-to-br from-gold/20 to-navy/10 text-navy/50 text-sm font-medium p-4 text-center">
                    St. Joseph Province
                  </div>
                  <div class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-navy/80 via-navy/30 to-transparent p-4 pt-10">
                    <p class="text-xs uppercase tracking-widest text-gold font-medium">Our Heritage</p>
                    <p class="text-sm text-white/95 font-display">Blessed Basil Moreau &amp; Fr. Jacques Dujarié</p>
                  </div>
                </div>
              </figure>

              <!-- Bottom Row: Portrait + Heritage Stat Card -->
              <div class="grid grid-cols-1 sm:grid-cols-5 gap-5 items-stretch">
                <figure class="sm:col-span-3 bg-white p-2.5 rounded-2xl shadow-royal border border-gold/20 group">
                  <div class="relative rounded-xl overflow-hidden bg-navy/5 aspect-[4/5] h-full">
                    <img
                      v-if="!img2Failed"
                      :src="aboutConfig?.image2_url || 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=600'"
                      alt="Blessed Basil Moreau, Founder of Holy Cross"
                      loading="lazy"
                      decoding="async"
                      @error="img2Failed = true"
                      class="w-full h-full object-cover object-top transition-transform duration-500 group-hover:scale-[1.02]"
                    />
                    <div v-else class="w-full h-full flex items-center justify-center bg-gradient-to-br from-royal-blue/20 to-gold/10 text-navy/50 text-sm font-medium p-4 text-center">
                      Blessed Basil Moreau
                    </div>
                  </div>
                </figure>

                <div class="hidden sm:flex sm:col-span-2 relative bg-gradient-to-br from-navy via-royal-blue-dark to-navy rounded-2xl p-5 text-white flex-col justify-between shadow-royal border border-gold/25 overflow-hidden">
                  <!-- Subtle Background Cross Pattern -->
                  <div class="absolute inset-0 opacity-5 pointer-events-none" style="background-image: radial-gradient(circle at 2px 2px, #d4af37 1px, transparent 0); background-size: 20px 20px;"></div>
                  <div class="absolute -bottom-6 -right-4 text-gold/10 text-8xl font-serif select-none pointer-events-none leading-none">✝</div>

                  <div class="relative z-10">
                    <div class="flex items-center gap-2 mb-3">
                      <span class="w-8 h-0.5 bg-gold rounded-full"></span>
                      <span class="text-[10px] uppercase tracking-[0.2em] text-gold font-semibold">Since 1853</span>
                    </div>
                    <p class="font-accent text-4xl font-bold text-gold leading-none mb-1.5">170+</p>
                    <p class="text-xs uppercase tracking-wider text-white/80 font-medium">Years in Bangladesh</p>
                    <p class="text-xs text-white/60 mt-2 leading-relaxed">
                      Serving in East Bengal since May 20, 1853.
                    </p>
                  </div>

                  <div class="relative z-10 my-4 py-3.5 border-y border-white/10">
                    <p class="text-xs uppercase tracking-widest text-gold/80 font-medium mb-1">Ave Crux, Spes Unica</p>
                    <p class="text-sm text-white/90 leading-relaxed italic font-display">
                      &ldquo;The cross is our only hope.&rdquo;
                    </p>
                    <p class="text-[11px] text-gold/90 font-medium mt-1.5">
                      — Blessed Basil Moreau, CSC
                    </p>
                  </div>

                  <div class="relative z-10 grid grid-cols-2 gap-2 text-center">
                    <div class="bg-white/5 border border-white/10 rounded-lg py-2 px-1">
                      <p class="text-sm font-bold text-gold">130+</p>
                      <p class="text-[10px] text-white/70 uppercase tracking-wide">Brothers</p>
                    </div>
                    <div class="bg-white/5 border border-white/10 rounded-lg py-2 px-1">
                      <p class="text-sm font-bold text-gold">22</p>
                      <p class="text-[10px] text-white/70 uppercase tracking-wide">Schools</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </ScrollReveal>
        </div>
      </div>
    </section>

    <!-- History Timeline -->
    <section class="below-fold-section py-20 md:py-32 bg-white relative overflow-hidden">
      <!-- Decorative Background -->
      <div class="absolute inset-0 pointer-events-none">
        <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] rounded-full" style="background: radial-gradient(circle, rgba(212,175,55,0.06) 0%, transparent 70%);"></div>
      </div>
      
      <div class="container-custom relative z-10">
        <ScrollReveal>
          <div class="text-center max-w-2xl mx-auto mb-16">
            <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
              Our Journey
            </span>
            <h2 class="section-title mb-4 relative inline-block">
              History Timeline
              <span class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
            </h2>
            <p class="section-subtitle mx-auto">
              From our arrival in 1853 to the present day, trace the journey of Holy Cross in Bangladesh.
            </p>
          </div>
        </ScrollReveal>

        <!-- Timeline -->
        <div class="relative">
          <!-- Center Line -->
          <div class="hidden md:block absolute left-1/2 top-0 bottom-0 w-1 bg-gradient-to-b from-gold via-royal-blue to-gold -translate-x-1/2 rounded-full"></div>

          <!-- Timeline Events -->
          <div class="space-y-12">
            <ScrollReveal
              v-for="(event, index) in historyEvents"
              :key="event.id"
              :y="index % 2 === 0 ? 50 : -50"
              class="md:grid md:grid-cols-2 md:gap-8 relative"
            >
              <!-- Left Side -->
              <div
                :class="[
                  'md:text-right',
                  index % 2 === 1 ? 'md:col-start-2 md:text-left' : ''
                ]"
              >
                <div
                  class="bg-cream rounded-xl p-6 shadow-card border border-gold/20 relative overflow-hidden group hover:shadow-gold transition-all duration-300"
                  :class="index % 2 === 1 ? 'md:ml-0' : ''"
                >
                  <!-- Gold Accent -->
                  <div class="absolute top-0 left-0 w-1 h-full bg-gradient-to-b from-gold to-gold-light"></div>
                  
                  <span class="inline-block px-4 py-1 bg-gradient-to-r from-gold to-gold-dark text-white text-sm font-bold rounded-full mb-3 shadow-gold-sm">
                    {{ event.year }}
                  </span>
                  <h3 class="font-display font-bold text-xl text-navy mb-2 group-hover:text-gold transition-colors">
                    {{ event.title }}
                  </h3>
                  <p class="text-body/70 text-sm leading-relaxed">
                    {{ event.description }}
                  </p>
                </div>
              </div>

              <!-- Center Dot -->
              <div class="hidden md:flex absolute left-1/2 top-6 -translate-x-1/2 z-10">
                <div class="w-6 h-6 rounded-full bg-gradient-to-br from-gold to-gold-dark border-4 border-white shadow-gold"></div>
              </div>

              <!-- Right Side (Empty for alternating) -->
              <div v-if="index % 2 === 1" class="hidden md:block md:col-start-1 md:row-start-1"></div>
            </ScrollReveal>
          </div>
        </div>
      </div>
    </section>

    <!-- Administration Team -->
    <section class="py-20 md:py-32 bg-cream relative overflow-hidden">
      <!-- Decorative Elements -->
      <div class="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
      
      <div class="container-custom">
        <ScrollReveal>
          <div class="text-center max-w-2xl mx-auto mb-16">
            <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
              Our Leadership
            </span>
            <h2 class="section-title mb-4 relative inline-block">
              Administration Team
              <span class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
            </h2>
            <p class="section-subtitle mx-auto">
              Meet the brothers who guide and lead St. Joseph Province in its mission.
            </p>
          </div>
        </ScrollReveal>

        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-8">
          <ScrollReveal
            v-for="(member, index) in teamMembers"
            :key="member.id"
            :delay="index * 0.08"
            class="card-royal group h-full flex flex-col"
          >
            <div class="relative aspect-[4/5] overflow-hidden bg-gradient-to-br from-royal-blue/10 to-gold/5">
              <img
                v-if="member.image"
                :src="member.image"
                :alt="member.name"
                loading="lazy"
                decoding="async"
                class="w-full h-full object-cover object-top transition-transform duration-500 group-hover:scale-[1.03]"
              />
              <div v-else class="w-full h-full flex items-center justify-center">
                <div class="w-24 h-24 rounded-full bg-gradient-to-br from-gold/25 to-gold/10 border border-gold/20 flex items-center justify-center">
                  <svg class="w-12 h-12 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
              </div>
              <div class="absolute inset-x-0 bottom-0 h-16 bg-gradient-to-t from-navy/20 to-transparent pointer-events-none"></div>
            </div>
            <div class="p-6 text-center flex-1 flex flex-col items-center justify-center">
              <span
                v-if="member.custom_role || member.role_display || member.role"
                class="inline-block px-3 py-1 bg-gold/10 text-gold-dark text-xs font-semibold uppercase tracking-wider rounded-full mb-3 border border-gold/20"
              >
                {{ member.custom_role || member.role_display || member.role }}
              </span>
              <h3 class="font-display font-bold text-lg text-navy mb-1.5 group-hover:text-gold transition-colors">
                {{ member.name }}
              </h3>
              <p v-if="member.bio" class="text-body/70 text-sm line-clamp-3 leading-relaxed">
                {{ member.bio }}
              </p>
            </div>
          </ScrollReveal>
        </div>
      </div>
    </section>
  </div>
</template>
