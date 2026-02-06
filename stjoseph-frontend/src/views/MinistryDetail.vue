<template>
  <div class="bg-gray-50 min-h-screen pt-[76px]">
    <!-- Breadcrumbs / Top Navigation -->
    <div class="bg-white border-b border-gray-100">
      <div class="container-custom py-4">
        <nav class="flex items-center text-sm font-medium text-body/60">
          <router-link to="/" class="hover:text-gold transition-colors">Home</router-link>
          <svg class="w-4 h-4 mx-2 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
          <router-link to="/ministries" class="hover:text-gold transition-colors">Ministries</router-link>
          <svg class="w-4 h-4 mx-2 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
          <span class="text-navy truncate max-w-[200px] md:max-w-none">{{ ministry?.name }}</span>
        </nav>
      </div>
    </div>

    <!-- Main Content Area -->
    <div class="container-custom py-12">
      <div v-if="loading" class="flex justify-center py-20">
        <div class="w-10 h-10 border-4 border-gold border-t-transparent rounded-full animate-spin"></div>
      </div>

      <div v-else-if="ministry" class="grid lg:grid-cols-12 gap-8 items-start">
        
        <!-- Left Column: Main Content (8 cols) -->
        <main class="lg:col-span-8 space-y-8">
          
          <!-- Header Section inside content -->
          <div>
            <div class="flex items-center gap-3 mb-4">
              <span v-if="ministry.category_display" 
                class="px-3 py-1 bg-gold/10 text-gold-dark border border-gold/20 rounded-full text-xs font-bold uppercase tracking-wider">
                {{ ministry.category_display }}
              </span>
            </div>
            <h1 class="font-display font-bold text-3xl md:text-4xl lg:text-5xl text-navy leading-tight mb-2">
              {{ ministry.name }}
            </h1>
            <p v-if="ministry.location" class="text-body/70 text-lg flex items-center gap-2">
              <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              {{ ministry.location }}
            </p>
          </div>

          <!-- Feature Image -->
          <div class="relative w-full aspect-video rounded-2xl overflow-hidden shadow-md border border-gray-100 group">
             <img
              :src="ministry.image || 'https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?w=1920'"
              :alt="ministry.name"
              class="absolute inset-0 w-full h-full object-cover transition-transform duration-700 group-hover:scale-105"
            />
          </div>

          <!-- Description -->
          <div class="bg-white rounded-2xl p-8 shadow-sm border border-gray-100">
             <h2 class="font-display font-bold text-2xl text-navy mb-6 pb-2 border-b border-gray-100">About this Ministry</h2>
             <div class="prose prose-lg max-w-none text-body/80 leading-relaxed whitespace-pre-wrap font-light">
                {{ ministry.description }}
             </div>
          </div>

        </main>

        <!-- Right Column: Sidebar (4 cols) -->
        <aside class="lg:col-span-4 space-y-6 sticky top-24">
          
          <!-- Contact Card -->
          <div class="bg-white rounded-2xl shadow-royal overflow-hidden border border-gold/20">
            <!-- Card Header -->
            <div class="bg-navy p-6 relative overflow-hidden">
               <div class="absolute top-0 right-0 w-20 h-20 bg-gold/10 rounded-full translate-x-10 -translate-y-10"></div>
               <h3 class="text-white font-display font-bold text-xl relative z-10">Overview</h3>
               <p class="text-white/60 text-sm relative z-10">Contact & Location Details</p>
            </div>
            
            <!-- Card Body -->
            <div class="p-6 space-y-6 bg-gradient-to-b from-white to-cream/20">
              
               <!-- Location -->
               <div v-if="ministry.location" class="flex items-start gap-4 p-3 rounded-lg hover:bg-gold/5 transition-colors">
                  <div class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center shrink-0 text-gold-dark mt-1">
                     <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                     </svg>
                  </div>
                  <div>
                     <h4 class="font-bold text-navy text-xs uppercase tracking-wider mb-1">Location</h4>
                     <p class="text-body text-sm font-medium">{{ ministry.location }}</p>
                     <p v-if="ministry.district" class="text-body/60 text-xs mt-0.5">{{ ministry.district }} District</p>
                  </div>
               </div>

               <!-- Contact Person -->
               <div v-if="ministry.contact_person" class="flex items-start gap-4 p-3 rounded-lg hover:bg-gold/5 transition-colors">
                  <div class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center shrink-0 text-gold-dark mt-1">
                     <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                     </svg>
                  </div>
                  <div>
                     <h4 class="font-bold text-navy text-xs uppercase tracking-wider mb-1">Head of Ministry</h4>
                     <p class="text-body text-sm font-medium">{{ ministry.contact_person }}</p>
                  </div>
               </div>

               <!-- Phone -->
               <div v-if="ministry.contact_phone" class="flex items-start gap-4 p-3 rounded-lg hover:bg-gold/5 transition-colors">
                  <div class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center shrink-0 text-gold-dark mt-1">
                     <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                     </svg>
                  </div>
                  <div>
                     <h4 class="font-bold text-navy text-xs uppercase tracking-wider mb-1">Phone</h4>
                     <a :href="`tel:${ministry.contact_phone}`" class="text-gold-dark font-medium text-sm hover:underline">
                        {{ ministry.contact_phone }}
                     </a>
                  </div>
               </div>

               <!-- Email -->
               <div v-if="ministry.contact_email" class="flex items-start gap-4 p-3 rounded-lg hover:bg-gold/5 transition-colors">
                  <div class="w-10 h-10 rounded-full bg-gold/10 flex items-center justify-center shrink-0 text-gold-dark mt-1">
                     <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                     </svg>
                  </div>
                  <div>
                     <h4 class="font-bold text-navy text-xs uppercase tracking-wider mb-1">Email</h4>
                     <a :href="`mailto:${ministry.contact_email}`" class="text-gold-dark font-medium text-sm hover:underline break-all">
                        {{ ministry.contact_email }}
                     </a>
                  </div>
               </div>
               
               <!-- Website -->
               <div v-if="ministry.website" class="pt-4 mt-2 border-t border-gray-100">
                  <a :href="ministry.website" target="_blank" rel="noopener noreferrer" 
                     class="flex items-center justify-center w-full py-3 bg-navy text-white rounded-xl font-medium shadow-lg hover:bg-navy/90 hover:shadow-xl transition-all group">
                     Visit Website
                     <svg class="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                     </svg>
                  </a>
               </div>

            </div>
          </div>

          <!-- Back Button -->
          <router-link to="/ministries" 
            class="flex items-center justify-center w-full py-4 bg-white border border-gray-200 text-body font-medium rounded-xl hover:bg-gray-50 hover:text-navy transition-colors mb-8 shadow-sm">
             <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
               <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
             </svg>
             Back to Ministries
          </router-link>

        </aside>

      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useApi } from '@/composables/useApi'
import type { Ministry } from '@/types'

const route = useRoute()
const { getMinistry, loading } = useApi()
const ministry = ref<Ministry | null>(null)

const fetchMinistry = async () => {
  const slug = route.params.slug as string
  if (slug) {
    ministry.value = await getMinistry(slug)
  }
}

onMounted(fetchMinistry)

watch(() => route.params.slug, fetchMinistry)
</script>
