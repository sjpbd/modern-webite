<template>
  <section class="relative h-screen min-h-[600px] overflow-hidden">
    <!-- Animated Gradient Background -->
    <div class="absolute inset-0 bg-gradient-royal">
      <div class="absolute inset-0 opacity-30">
        <div class="absolute top-1/4 left-1/4 w-96 h-96 bg-royal-blue rounded-full blur-3xl animate-pulse"></div>
        <div class="absolute bottom-1/4 right-1/4 w-64 h-64 bg-gold rounded-full blur-3xl animate-pulse" style="animation-delay: 1s;"></div>
      </div>
    </div>
    
    <!-- Decorative Pattern Overlay -->
    <div class="absolute inset-0 opacity-5" style="background-image: url('data:image/svg+xml,%3Csvg width=\'60\' height=\'60\' viewBox=\'0 0 60 60\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cg fill=\'none\' fill-rule=\'evenodd\'%3E%3Cg fill=\'%23d4af37\' fill-opacity=\'1\'%3E%3Cpath d=\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E');"></div>

    <!-- Background Images -->
    <div class="absolute inset-0">
      <TransitionGroup name="fade">
        <div
          v-for="(slide, index) in slides"
          :key="slide.id"
          v-show="currentSlide === index"
          class="absolute inset-0"
        >
          <img
            :src="slide.image_url || slide.image || '/images/hero-default.jpg'"
            :alt="slide.title"
            class="w-full h-full object-cover"
          />
          <div class="absolute inset-0 bg-gradient-to-r from-navy/90 via-navy/70 to-navy/50"></div>
        </div>
      </TransitionGroup>
    </div>

    <!-- Floating Decorations -->
    <div class="absolute inset-0 pointer-events-none overflow-hidden">
      <!-- Gold Cross Decorations -->
      <div class="absolute top-20 left-10 text-gold/20 text-6xl animate-float">✝</div>
      <div class="absolute bottom-32 right-20 text-gold/20 text-4xl animate-float" style="animation-delay: 1s;">✝</div>
      <div class="absolute top-1/3 right-1/4 text-gold/10 text-3xl animate-float" style="animation-delay: 2s;">✝</div>
      
      <!-- Floating Circles -->
      <div class="absolute top-1/4 left-1/3 w-4 h-4 rounded-full bg-gold/30 animate-float"></div>
      <div class="absolute bottom-1/4 right-1/3 w-3 h-3 rounded-full bg-gold/20 animate-float" style="animation-delay: 0.5s;"></div>
      <div class="absolute top-1/2 right-20 w-2 h-2 rounded-full bg-gold/40 animate-float" style="animation-delay: 1.5s;"></div>
    </div>

    <!-- Content -->
    <div class="relative h-full flex items-center">
      <div class="container-custom">
        <div class="max-w-3xl">
          <!-- Decorative Frame -->
          <div class="relative p-8 md:p-12">
            <!-- Corner Ornaments -->
            <div class="corner-ornament corner-ornament-tl"></div>
            <div class="corner-ornament corner-ornament-tr"></div>
            <div class="corner-ornament corner-ornament-bl"></div>
            <div class="corner-ornament corner-ornament-br"></div>
            
            <Transition
              enter-active-class="transition-all duration-700 ease-out"
              enter-from-class="opacity-0 translate-y-8"
              enter-to-class="opacity-100 translate-y-0"
              mode="out-in"
            >
              <div :key="currentSlide" class="text-center md:text-left">
                <!-- Gold Line Accent -->
                <div class="w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mb-6 mx-auto md:mx-0"></div>
                
                <h1 class="text-4xl md:text-5xl lg:text-6xl font-accent font-bold text-white mb-6 leading-tight drop-shadow-lg">
                  {{ slides[currentSlide]?.title }}
                </h1>
                <p class="text-lg md:text-xl text-white/90 mb-8 font-light">
                  {{ slides[currentSlide]?.subtitle }}
                </p>
                <div class="flex flex-wrap gap-4 justify-center md:justify-start">
                  <RouterLink
                    :to="slides[currentSlide]?.button_link || '/about'"
                    class="btn-primary"
                  >
                    {{ slides[currentSlide]?.button_text || 'Learn More' }}
                  </RouterLink>
                  <RouterLink
                    to="/contact"
                    class="btn-outline border-white text-white hover:bg-white hover:text-navy"
                  >
                    Contact Us
                  </RouterLink>
                </div>
              </div>
            </Transition>
          </div>
        </div>
      </div>
    </div>

    <!-- Slide Indicators -->
    <div class="absolute bottom-8 left-1/2 -translate-x-1/2 flex gap-3">
      <button
        v-for="(_, index) in slides"
        :key="index"
        @click="goToSlide(index)"
        class="h-3 rounded-full transition-all duration-300"
        :class="currentSlide === index ? 'bg-gold w-10 shadow-gold' : 'bg-white/40 w-3 hover:bg-white/60'"
      />
    </div>

    <!-- Navigation Arrows -->
    <button
      @click="prevSlide"
      class="absolute left-4 md:left-8 top-1/2 -translate-y-1/2 w-14 h-14 rounded-full bg-white/10 backdrop-blur-sm flex items-center justify-center text-white hover:bg-gold transition-all duration-300 hover:scale-110 border border-white/20"
    >
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
      </svg>
    </button>
    <button
      @click="nextSlide"
      class="absolute right-4 md:right-8 top-1/2 -translate-y-1/2 w-14 h-14 rounded-full bg-white/10 backdrop-blur-sm flex items-center justify-center text-white hover:bg-gold transition-all duration-300 hover:scale-110 border border-white/20"
    >
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
      </svg>
    </button>

    <!-- Scroll Indicator -->
    <div class="absolute bottom-8 right-8 hidden md:flex flex-col items-center gap-2 text-white/60">
      <span class="text-xs uppercase tracking-wider font-medium">Scroll</span>
      <div class="w-6 h-10 rounded-full border-2 border-white/30 flex justify-center pt-2">
        <div class="w-1.5 h-3 bg-gold rounded-full animate-bounce"></div>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useApi } from '@/composables/useApi'
import type { HeroSlide } from '@/types'

const { getHeroSlides } = useApi()

const slides = ref<HeroSlide[]>([
  {
    id: 1,
    title: 'Welcome to St. Joseph Province',
    subtitle: 'A community of faith, service, and education',
    image: 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=1920',
    button_text: 'Explore Our Mission',
    button_link: '/about',
  },
  {
    id: 2,
    title: 'Educating Hearts and Minds',
    subtitle: 'Following the vision of Blessed Basil Moreau',
    image: 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=1920',
    button_text: 'Our Ministries',
    button_link: '/ministries',
  },
  {
    id: 3,
    title: 'Serving the Poor and Marginalized',
    subtitle: 'Making a difference in communities across Bangladesh',
    image: 'https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?w=1920',
    button_text: 'Get Involved',
    button_link: '/contact',
  },
])

const currentSlide = ref(0)
let autoPlayInterval: ReturnType<typeof setInterval> | null = null

const nextSlide = () => {
  currentSlide.value = (currentSlide.value + 1) % slides.value.length
}

const prevSlide = () => {
  currentSlide.value = (currentSlide.value - 1 + slides.value.length) % slides.value.length
}

const goToSlide = (index: number) => {
  currentSlide.value = index
  resetAutoPlay()
}

const resetAutoPlay = () => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
  autoPlayInterval = setInterval(nextSlide, 6000)
}

onMounted(async () => {
  const fetchedSlides = await getHeroSlides()
  if (fetchedSlides.length > 0) {
    slides.value = fetchedSlides
  }
  resetAutoPlay()
})

onUnmounted(() => {
  if (autoPlayInterval) {
    clearInterval(autoPlayInterval)
  }
})
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 1s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
