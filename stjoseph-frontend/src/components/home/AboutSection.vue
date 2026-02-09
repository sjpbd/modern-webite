<template>
  <section ref="sectionRef" class="py-20 md:py-32 bg-cream relative overflow-hidden">
    <!-- Decorative Elements -->
    <div class="absolute top-0 right-0 w-96 h-96 bg-gold/5 rounded-full -translate-y-1/2 translate-x-1/2 blur-3xl"></div>
    <div class="absolute bottom-0 left-0 w-64 h-64 bg-royal-blue/5 rounded-full translate-y-1/2 -translate-x-1/2 blur-3xl"></div>
    
    <div class="container-custom relative z-10">
      <div class="grid lg:grid-cols-2 gap-12 lg:gap-20 items-center">
        <!-- Image -->
        <div ref="imageRef" class="relative">
          <div class="relative rounded-2xl overflow-hidden shadow-royal">
            <img
              src="https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=800"
              alt="Holy Cross Brothers"
              class="w-full h-[500px] object-cover"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-navy/30 to-transparent"></div>
            
            <!-- Gold Corner Frame -->
            <div class="absolute top-4 left-4 w-16 h-16 border-t-4 border-l-4 border-gold rounded-tl-xl"></div>
            <div class="absolute top-4 right-4 w-16 h-16 border-t-4 border-r-4 border-gold rounded-tr-xl"></div>
            <div class="absolute bottom-4 left-4 w-16 h-16 border-b-4 border-l-4 border-gold rounded-bl-xl"></div>
            <div class="absolute bottom-4 right-4 w-16 h-16 border-b-4 border-r-4 border-gold rounded-br-xl"></div>
          </div>
          
          <!-- Floating Card -->
          <div class="absolute -bottom-8 -right-4 md:right-8 bg-white rounded-xl shadow-gold p-6 max-w-xs border border-gold/20">
            <div class="flex items-center gap-4 mb-4">
              <div class="w-14 h-14 rounded-full bg-gradient-to-br from-gold to-gold-dark flex items-center justify-center shadow-gold">
                <svg class="w-7 h-7 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <div>
                <p class="text-3xl font-accent font-bold text-gold">170+</p>
                <p class="text-sm text-body/70">Years of Service</p>
              </div>
            </div>
            <p class="text-sm text-body/80">Since 1853, serving the people of Bangladesh with dedication and love.</p>
          </div>

          <!-- Decorative Elements -->
          <div class="absolute -top-4 -left-4 w-24 h-24 bg-gold/10 rounded-full -z-10"></div>
          <div class="absolute -bottom-4 left-1/4 w-16 h-16 bg-royal-blue/10 rounded-full -z-10"></div>
        </div>

        <!-- Content -->
        <div ref="contentRef" class="lg:pl-8">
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
import { onMounted, ref } from 'vue'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

gsap.registerPlugin(ScrollTrigger)

const sectionRef = ref(null)
const imageRef = ref(null)
const contentRef = ref(null)

onMounted(() => {
  if (!sectionRef.value) return
  
  gsap.context(() => {
    // Image animation
    gsap.from(imageRef.value, {
      scrollTrigger: {
        trigger: imageRef.value,
        start: 'top 80%',
      },
      x: -50,
      opacity: 0,
      duration: 1,
      ease: 'power3.out'
    })

    // Content animation
    gsap.from(contentRef.value, {
      scrollTrigger: {
        trigger: contentRef.value,
        start: 'top 80%',
      },
      x: 50,
      opacity: 0,
      duration: 1,
      ease: 'power3.out',
      delay: 0.2
    })
  }, sectionRef.value)
})
</script>
