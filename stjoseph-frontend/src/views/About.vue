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
                    Our Mission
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
                    Our Vision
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
                    Our Values
                  </h3>
                  <p>{{ aboutConfig?.values_text || 'Faith, Excellence, Service, Community, and Justice. These values guide everything we do, from the classroom to the parish, from the rehabilitation center to the remote villages where we serve.' }}</p>
                </div>
              </div>
            </div>
          </ScrollReveal>
          <ScrollReveal :delay="0.3">
            <div class="relative">
              <div class="grid grid-cols-2 gap-4">
                <div class="relative">
                  <img
                    :src="aboutConfig?.image1_url || 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=400'"
                    alt="Mission Image"
                    class="rounded-2xl shadow-royal w-full h-64 object-cover"
                  />
                  <div class="absolute -bottom-3 -right-3 w-full h-full border-2 border-gold rounded-2xl -z-10"></div>
                </div>
                <div class="relative mt-8">
                  <img
                    :src="aboutConfig?.image2_url || 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=400'"
                    alt="Vision Image"
                    class="rounded-2xl shadow-royal w-full h-64 object-cover"
                  />
                  <div class="absolute -bottom-3 -right-3 w-full h-full border-2 border-royal-blue rounded-2xl -z-10"></div>
                </div>
              </div>
              <!-- Decorative Elements -->
              <div class="absolute -top-4 -left-4 w-24 h-24 bg-gold/10 rounded-full -z-10"></div>
              <div class="absolute -bottom-4 left-1/4 w-16 h-16 bg-royal-blue/10 rounded-full -z-10"></div>
            </div>
          </ScrollReveal>
        </div>
      </div>
    </section>

    <!-- History Timeline -->
    <section class="py-20 md:py-32 bg-white relative overflow-hidden">
      <!-- Decorative Background -->
      <div class="absolute inset-0 opacity-5">
        <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-gold rounded-full blur-3xl"></div>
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
            :delay="index * 0.1"
            class="card-royal group h-full"
          >
            <div class="relative h-64 overflow-hidden bg-gradient-to-br from-royal-blue/10 to-royal-blue/5">
              <img
                v-if="member.image"
                :src="member.image"
                :alt="member.name"
                class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
              />
              <div v-else class="w-full h-full flex items-center justify-center">
                <div class="w-24 h-24 rounded-full bg-gradient-to-br from-gold/30 to-gold/10 flex items-center justify-center">
                  <svg class="w-12 h-12 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                  </svg>
                </div>
              </div>
              
              <!-- Gold Corner Accents -->
              <div class="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-gold/50 rounded-tl-lg group-hover:w-full group-hover:h-full group-hover:border-gold/20 transition-all duration-500"></div>
            </div>
            <div class="p-6 text-center">
              <span class="inline-block px-3 py-1 bg-gradient-to-r from-gold/10 to-transparent text-gold text-xs font-bold rounded-full mb-3 border border-gold/20">
                {{ member.custom_role || member.role_display }}
              </span>
              <h3 class="font-display font-bold text-lg text-navy mb-1 group-hover:text-gold transition-colors">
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
