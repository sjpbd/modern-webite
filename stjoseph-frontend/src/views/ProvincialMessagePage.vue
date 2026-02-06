<template>
  <div class="min-h-screen bg-background font-body">
    <PageHeader 
      title="Message from the Provincial" 
      subtitle="Leading with Faith, Serving with Love"
      image="/images/banner-generic.jpg"
    />

    <section class="py-16 md:py-24 bg-gradient-to-b from-white to-cream relative overflow-hidden">
      <!-- Background Decorative Elements -->
      <div class="absolute top-0 left-0 w-full h-full opacity-20 pointer-events-none">
         <div class="absolute right-1/4 top-20 w-96 h-96 bg-gold/10 rounded-full blur-3xl"></div>
         <div class="absolute left-1/4 bottom-20 w-64 h-64 bg-royal-blue/10 rounded-full blur-3xl"></div>
      </div>

      <div class="container-custom relative z-10">
        <div class="max-w-5xl mx-auto">
          
          <!-- Provincial Info Card -->
          <div class="bg-white rounded-2xl shadow-royal p-8 md:p-12 mb-12 border border-gold/10">
            <div class="flex flex-col md:flex-row gap-8 items-start">
              
              <!-- Image - Smaller and more compact -->
              <div class="flex-shrink-0 mx-auto md:mx-0">
                <div class="relative w-48 h-48 rounded-xl overflow-hidden shadow-lg border-4 border-gold/20">
                  <img 
                    :src="siteInfo?.provincial_image_url || siteInfo?.provincial_image || '/images/provincial-placeholder.jpg'" 
                    :alt="siteInfo?.provincial_name || 'Provincial Superior'"
                    class="w-full h-full object-cover object-center"
                    @error="handleImageError"
                  />
                  <!-- Gold corner accent -->
                  <div class="absolute top-0 left-0 w-12 h-12 border-t-4 border-l-4 border-gold"></div>
                  <div class="absolute bottom-0 right-0 w-12 h-12 border-b-4 border-r-4 border-gold"></div>
                </div>
              </div>

              <!-- Provincial Details -->
              <div class="flex-1 text-center md:text-left">
                <div class="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-gold/10 text-gold-dark font-medium text-sm mb-4">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z" />
                  </svg>
                  Provincial Superior
                </div>
                
                <h2 class="font-display font-bold text-3xl md:text-4xl text-navy mb-3">
                  {{ siteInfo?.provincial_name || 'Rev. Br. Subal Lawrence Rozario, CSC' }}
                </h2>
                
                <p class="text-body/70 text-lg mb-6">
                  Congregation of Holy Cross
                </p>

                <!-- Decorative divider -->
                <div class="flex items-center gap-4 mb-6">
                  <div class="h-px flex-1 bg-gradient-to-r from-transparent via-gold/30 to-transparent"></div>
                  <div class="w-2 h-2 rounded-full bg-gold"></div>
                  <div class="h-px flex-1 bg-gradient-to-r from-transparent via-gold/30 to-transparent"></div>
                </div>

                <p class="text-body/60 italic">
                  "Faith and hope for a better tomorrow through education and service"
                </p>
              </div>
            </div>
          </div>

          <!-- Message Content -->
          <div class="bg-white rounded-2xl shadow-card p-8 md:p-12 border border-gold/5">
            <div class="prose prose-lg max-w-none text-body/80 leading-relaxed">
              <!-- Dynamic Message -->
              <div v-if="siteInfo?.provincial_message" class="whitespace-pre-line space-y-6 text-justify">
                {{ siteInfo.provincial_message }}
              </div>
              
              <!-- Fallback Message -->
              <div v-else class="space-y-6 text-justify">
                <p class="text-xl font-medium text-navy first-letter:text-5xl first-letter:font-display first-letter:text-gold first-letter:mr-2 first-letter:float-left">
                  Welcome to the St. Joseph Province website. It is my great joy to welcome you to our community online.
                  As Brothers of Holy Cross, we are dedicated to the mission of education and service, following the footsteps of our founder, Blessed Basil Moreau.
                </p>
                <p>
                  Our province has been a beacon of hope in Bangladesh since 1853, establishing schools, rehabilitation centers, and pastoral ministries to serve the people of God. We strive to educate hearts and minds, building a society based on justice and love.
                </p>
                <p>
                  Through our various apostolates, we continue the mission of Holy Cross—to make God known, loved, and served. We invite you to journey with us as we serve the marginalized, educate the young, and bring hope to those in need.
                </p>
                <p>
                  I invite you to explore our website to learn more about our ministries, our history, and our brothers who have dedicated their lives to serving Christ in others. May God bless you abundantly.
                </p>
              </div>
            </div>

            <!-- Quote Section -->
            <div class="mt-12 pt-8 border-t border-gold/20">
              <div class="bg-gradient-to-br from-navy/5 to-gold/5 rounded-xl p-8 border-l-4 border-gold">
                <figure class="text-center">
                  <svg class="w-12 h-12 text-gold/30 mx-auto mb-4" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M14.017 21v-7.391c0-5.704 3.731-9.57 8.983-10.609l.995 2.151c-2.432.917-3.995 3.638-3.995 5.849h4v10h-9.983zm-14.017 0v-7.391c0-5.704 3.748-9.57 9-10.609l.996 2.151c-2.433.917-3.996 3.638-3.996 5.849h3.983v10h-9.983z" />
                  </svg>
                  <blockquote class="font-accent text-2xl md:text-3xl text-navy italic mb-6 leading-relaxed">
                    "We must not only be men of prayer, but men whose prayer is effective."
                  </blockquote>
                  <figcaption class="text-gold font-semibold text-lg">
                    — Blessed Basil Moreau
                    <span class="block text-sm text-body/60 font-normal mt-1">Founder, Congregation of Holy Cross</span>
                  </figcaption>
                </figure>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import type { SiteInfo } from '@/types'

const { getSiteInfo } = useApi()
const siteInfo = ref<SiteInfo | null>(null)

const handleImageError = (e: Event) => {
  const target = e.target as HTMLImageElement
  // Fallback if image fails to load
  target.src = 'https://placehold.co/400x400/1e3a8a/d4af37?text=Provincial' 
}

onMounted(async () => {
  siteInfo.value = await getSiteInfo()
})
</script>
