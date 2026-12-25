<template>
  <section class="py-20 md:py-28 bg-white relative overflow-hidden">
    <!-- Background Elements -->
    <div class="absolute top-0 left-0 w-full h-full opacity-30 pointer-events-none">
       <div class="absolute -left-20 top-20 w-96 h-96 bg-gold/10 rounded-full blur-3xl"></div>
       <div class="absolute right-0 bottom-0 w-full h-full bg-[url('/images/pattern-grid.svg')] opacity-5"></div>
    </div>

    <div class="container-custom relative z-10">
      <div class="grid lg:grid-cols-12 gap-12 lg:gap-16 items-center">
        
        <!-- Image Column (5 cols) -->
        <div class="lg:col-span-5 order-2 lg:order-1 relative">
          <div class="relative mx-auto max-w-sm lg:max-w-none">
            <!-- Main Image Frame -->
            <div class="relative rounded-2xl overflow-hidden shadow-2xl border-4 border-white z-10">
              <img 
                :src="siteInfo?.provincial_image_url || siteInfo?.provincial_image || '/images/provincial-placeholder.jpg'" 
                :alt="siteInfo?.provincial_name || 'Br. Ripon James Gomes, CSC'"
                class="w-full h-[500px] object-cover object-top"
                @error="handleImageError"
              />
              
              <!-- Gradient Overlay at bottom for name -->
              <div class="absolute bottom-0 left-0 w-full h-32 bg-gradient-to-t from-navy to-transparent"></div>
              
              <!-- Name Badge -->
              <div class="absolute bottom-6 left-6 right-6 text-white">
                <h3 class="font-display font-bold text-xl md:text-2xl leading-tight">
                  {{ siteInfo?.provincial_name || 'Br. Ripon James Gomes, CSC' }}
                </h3>
                <p class="text-gold font-accent text-base mt-1">Provincial</p>
                <p class="text-white/80 text-xs uppercase tracking-wider mt-0.5">St. Joseph Province Bangladesh</p>
              </div>
            </div>

            <!-- Decorative Frames behind -->
            <div class="absolute top-4 -right-4 w-full h-full border-2 border-gold/30 rounded-2xl -z-10"></div>
            <div class="absolute -top-4 -left-4 w-24 h-24 bg-gold/10 rounded-full -z-10 blur-xl"></div>
          </div>
        </div>

        <!-- Content Column (7 cols) -->
        <div class="lg:col-span-7 order-1 lg:order-2">
          <span class="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-gold/10 text-gold-dark font-medium text-sm mb-6">
            <span class="w-2 h-2 rounded-full bg-gold animate-pulse"></span>
            Message from the Provincial
          </span>
          
          <h2 class="section-title mb-8">
            Leading with Faith,<br>Serving with Love
          </h2>

          <div class="prose prose-lg text-body/80 space-y-6">
            <!-- Dynamic Message -->
             <div v-if="siteInfo?.provincial_message" class="whitespace-pre-line">
              {{ siteInfo.provincial_message }}
            </div>
            
            <!-- Fallback Message -->
            <div v-else>
              <p>
                Welcome to the St. Joseph Province website. It is my great joy to welcome you to our community online.
                As Brothers of Holy Cross, we are dedicated to the mission of education and service, following the footsteps of our founder, Blessed Basil Moreau.
              </p>
              <p>
                Our province has been a beacon of hope in Bangladesh since 1853, establishing schools, rehabilitation centers, and pastoral ministries to serve the people of God. We strive to educate hearts and minds, building a society based on justice and love.
              </p>
              <p>
                I invite you to explore our website to learn more about our ministries, our history, and our brothers who have dedicated their lives to serving Christ in others.
              </p>
            </div>
          </div>

          <!-- Signature / Quote -->
          <div class="mt-10 pt-8 border-t border-gray-100">
             <figure>
              <blockquote class="font-accent text-xl text-navy italic mb-4">
                "We must not only be men of prayer, but men whose prayer is effective."
              </blockquote>
              <figcaption class="text-gold font-medium">— Blessed Basil Moreau</figcaption>
             </figure>
          </div>
        </div>

      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { SiteInfo } from '@/types'

const { getSiteInfo } = useApi()
const siteInfo = ref<SiteInfo | null>(null)

const handleImageError = (e: Event) => {
  const target = e.target as HTMLImageElement
  // Fallback if image fails to load
  target.src = 'https://placehold.co/600x800/1e3a8a/d4af37?text=Provincial+Superior' 
}

onMounted(async () => {
  siteInfo.value = await getSiteInfo()
})
</script>
