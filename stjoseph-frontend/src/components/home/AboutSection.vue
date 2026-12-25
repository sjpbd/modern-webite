<template>
  <section ref="sectionRef" class="py-20 md:py-32 bg-cream relative overflow-hidden">
    <!-- Decorative Elements -->
    <div class="absolute top-0 right-0 w-96 h-96 rounded-full -translate-y-1/2 translate-x-1/2 pointer-events-none" style="background: radial-gradient(circle, rgba(212,175,55,0.08) 0%, transparent 70%);"></div>
    <div class="absolute bottom-0 left-0 w-64 h-64 rounded-full translate-y-1/2 -translate-x-1/2 pointer-events-none" style="background: radial-gradient(circle, rgba(30,58,138,0.08) 0%, transparent 70%);"></div>
    
    <div class="container-custom relative z-10">
      <div class="grid lg:grid-cols-2 gap-12 lg:gap-20 items-center">
        <!-- Auto-Changing Image Gallery -->
        <div
          ref="imageRef"
          class="relative about-reveal-left"
          :class="{ 'is-visible': isVisible }"
          @mouseenter="pauseGallery"
          @mouseleave="resumeGallery"
        >
          <div class="bg-white p-3 rounded-2xl shadow-royal border border-gold/20">
            <div class="relative rounded-xl overflow-hidden bg-navy/5 aspect-[4/3]">
              <div
                v-for="(item, idx) in galleryImages"
                :key="item.id || idx"
                class="absolute inset-0 transition-all duration-700 ease-out"
                :class="currentImage === idx ? 'opacity-100 scale-100 z-10' : 'opacity-0 scale-[1.03] z-0 pointer-events-none'"
              >
                <img
                  v-if="!failedImages[idx]"
                  :src="item.image_url"
                  :alt="item.caption || 'Holy Cross Brothers Ministry'"
                  :loading="idx === 0 ? 'eager' : 'lazy'"
                  decoding="async"
                  @error="failedImages[idx] = true"
                  class="w-full h-full object-cover"
                />
                <div v-else class="w-full h-full flex items-center justify-center bg-gradient-to-br from-navy via-royal-blue-dark to-navy text-white/80 font-display text-lg p-6 text-center">
                  St. Joseph Province · Since 1853
                </div>
              </div>

              <div class="absolute inset-0 bg-gradient-to-t from-navy/50 via-transparent to-transparent pointer-events-none z-20"></div>

              <!-- Caption & Slide Dots -->
              <div class="absolute bottom-3.5 left-4 right-4 z-30 flex flex-col gap-2">
                <p
                  v-if="galleryImages[currentImage]?.caption"
                  class="text-xs sm:text-sm text-white/95 font-medium drop-shadow line-clamp-1"
                >
                  {{ galleryImages[currentImage].caption }}
                </p>
                <div v-if="galleryImages.length > 1" class="flex items-center gap-1.5">
                  <button
                    v-for="(item, idx) in galleryImages"
                    :key="item.id || idx"
                    type="button"
                    @click="goToImage(idx)"
                    :aria-label="`Show image ${idx + 1}`"
                    class="h-1.5 rounded-full transition-all duration-300"
                    :class="currentImage === idx ? 'w-6 bg-gold' : 'w-2 bg-white/55 hover:bg-white/80'"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Content -->
        <div
          ref="contentRef"
          class="lg:pl-8 about-reveal-right"
          :class="{ 'is-visible': isVisible }"
        >
          <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
            About Us
          </span>
          <h2 class="section-title mb-6 relative">
            A Legacy of Faith,<br>Service & Education
            <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
          </h2>
          <div class="space-y-4 text-body/80 leading-relaxed mb-8">
            <p>
              In 1851, Propaganda Fide asked Blessed Basile Moreau if Holy Cross would assume responsibility 
              for the Church's mission in East Bengal. On May 20, 1853, the first group of priests, brothers, 
              and sisters arrived in Calcutta and made their way to Dhaka.
            </p>
            <p>
              Today, St. Joseph Province consists of 130 Brothers who serve in various apostolates across 
              Bangladesh and beyond. We run 22 schools, 2 technical schools, 10 hostels, and 1 ashram, 
              touching the lives of thousands through education, rehabilitation, and social work.
            </p>
          </div>

          <!-- Features -->
          <div class="grid sm:grid-cols-2 gap-4 mb-8">
            <div class="flex items-start gap-3 p-4 bg-white rounded-xl shadow-card border-l-4 border-gold">
              <div class="w-10 h-10 rounded-lg bg-gold/20 flex items-center justify-center flex-shrink-0">
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
                </svg>
              </div>
              <div>
                <h4 class="font-display font-semibold text-navy mb-1">Quality Education</h4>
                <p class="text-sm text-body/70">Educating hearts and minds since 1853</p>
              </div>
            </div>
            <div class="flex items-start gap-3 p-4 bg-white rounded-xl shadow-card border-l-4 border-royal-blue">
              <div class="w-10 h-10 rounded-lg bg-royal-blue/20 flex items-center justify-center flex-shrink-0">
                <svg class="w-5 h-5 text-royal-blue" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                </svg>
              </div>
              <div>
                <h4 class="font-display font-semibold text-navy mb-1">Social Service</h4>
                <p class="text-sm text-body/70">Serving the poor and marginalized</p>
              </div>
            </div>
            <div class="flex items-start gap-3 p-4 bg-white rounded-xl shadow-card border-l-4 border-gold">
              <div class="w-10 h-10 rounded-lg bg-gold/20 flex items-center justify-center flex-shrink-0">
                <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
                </svg>
              </div>
              <div>
                <h4 class="font-display font-semibold text-navy mb-1">Community Life</h4>
                <p class="text-sm text-body/70">Living together in faith and prayer</p>
              </div>
            </div>
            <div class="flex items-start gap-3 p-4 bg-white rounded-xl shadow-card border-l-4 border-royal-blue">
              <div class="w-10 h-10 rounded-lg bg-royal-blue/20 flex items-center justify-center flex-shrink-0">
                <svg class="w-5 h-5 text-royal-blue" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                </svg>
              </div>
              <div>
                <h4 class="font-display font-semibold text-navy mb-1">Spiritual Growth</h4>
                <p class="text-sm text-body/70">Deepening our relationship with God</p>
              </div>
            </div>
          </div>

          <RouterLink to="/about" class="btn-primary">
            Learn More About Us
            <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
            </svg>
          </RouterLink>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'
import { useApi } from '@/composables/useApi'
import type { AboutGalleryImage } from '@/types'

const { getAboutPageConfig } = useApi()

const defaultGallery: AboutGalleryImage[] = [
  {
    id: 1,
    image_url: 'https://images.unsplash.com/photo-1509062522246-3755977927d7?w=1000',
    caption: 'Educating hearts and minds',
    order: 1,
  },
  {
    id: 2,
    image_url: 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=1000',
    caption: 'A legacy of scholarship and formation',
    order: 2,
  },
  {
    id: 3,
    image_url: 'https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=1000',
    caption: 'Serving communities with compassion',
    order: 3,
  },
]

const sectionRef = ref<HTMLElement | null>(null)
const isVisible = ref(false)
const galleryImages = ref<AboutGalleryImage[]>([])
const currentImage = ref(0)
const failedImages = ref<Record<number, boolean>>({})
const prefersReducedMotion = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches

let observer: IntersectionObserver | null = null
let galleryTimer: ReturnType<typeof setInterval> | null = null

const startGalleryTimer = () => {
  if (prefersReducedMotion || galleryImages.value.length <= 1) return
  stopGalleryTimer()
  galleryTimer = setInterval(() => {
    currentImage.value = (currentImage.value + 1) % galleryImages.value.length
  }, 4500)
}

const stopGalleryTimer = () => {
  if (galleryTimer) {
    clearInterval(galleryTimer)
    galleryTimer = null
  }
}

const pauseGallery = () => stopGalleryTimer()
const resumeGallery = () => startGalleryTimer()

const goToImage = (index: number) => {
  currentImage.value = index
  startGalleryTimer()
}

onMounted(async () => {
  if (sectionRef.value) {
    if (prefersReducedMotion || !('IntersectionObserver' in window)) {
      isVisible.value = true
    } else {
      observer = new IntersectionObserver(
        (entries) => {
          for (const entry of entries) {
            if (entry.isIntersecting) {
              isVisible.value = true
              observer?.disconnect()
              observer = null
              break
            }
          }
        },
        { threshold: 0.15 }
      )
      observer.observe(sectionRef.value)
    }
  }

  try {
    const config = await getAboutPageConfig()
    if (config?.home_gallery && config.home_gallery.length > 0) {
      galleryImages.value = config.home_gallery
      currentImage.value = 0
    } else {
      galleryImages.value = defaultGallery
    }
  } catch {
    galleryImages.value = defaultGallery
  }

  startGalleryTimer()
})

onUnmounted(() => {
  observer?.disconnect()
  observer = null
  stopGalleryTimer()
})
</script>

<style scoped>
.about-reveal-left,
.about-reveal-right {
  opacity: 0;
  transition:
    opacity 0.75s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.75s cubic-bezier(0.22, 1, 0.36, 1);
}

.about-reveal-left {
  transform: translate3d(-32px, 0, 0);
}

.about-reveal-right {
  transform: translate3d(32px, 0, 0);
  transition-delay: 0.12s;
}

.about-reveal-left.is-visible,
.about-reveal-right.is-visible {
  opacity: 1;
  transform: translate3d(0, 0, 0);
}

@media (prefers-reduced-motion: reduce) {
  .about-reveal-left,
  .about-reveal-right {
    opacity: 1;
    transform: none;
    transition: none;
  }
}
</style>
