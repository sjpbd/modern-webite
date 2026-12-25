<template>
  <section class="below-fold-section py-20 md:py-32 bg-gradient-to-r from-royal-blue via-royal-blue-dark to-royal-blue relative overflow-hidden">
    <!-- Background Pattern -->
    <div class="absolute inset-0 opacity-10">
      <div class="absolute top-0 left-0 w-full h-full" style="background-image: radial-gradient(circle at 2px 2px, white 1px, transparent 0); background-size: 40px 40px;"></div>
    </div>
    
    <!-- Decorative Elements -->
    <div class="absolute top-0 left-0 w-64 h-64 rounded-full -translate-x-1/2 -translate-y-1/2 pointer-events-none" style="background: radial-gradient(circle, rgba(212,175,55,0.16) 0%, transparent 70%);"></div>
    <div class="absolute bottom-0 right-0 w-48 h-48 rounded-full translate-x-1/3 translate-y-1/3 pointer-events-none" style="background: radial-gradient(circle, rgba(212,175,55,0.16) 0%, transparent 70%);"></div>
    
    <!-- Floating Crosses -->
    <div class="absolute top-20 left-20 text-gold/20 text-4xl animate-float">✝</div>
    <div class="absolute bottom-20 right-20 text-gold/10 text-3xl animate-float" style="animation-delay: 1s;">✝</div>
    
    <!-- Gold Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>

    <div class="container-custom relative z-10">
      <div class="max-w-4xl mx-auto text-center">
        <!-- Gold Line Accent -->
        <div class="w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mx-auto mb-8"></div>
        
        <h2 class="text-3xl md:text-4xl lg:text-5xl font-accent font-bold text-white mb-6 drop-shadow-lg">
          Join Us in Our Mission
        </h2>
        <p class="text-lg text-white/90 mb-10 max-w-2xl mx-auto">
          Whether through prayer, donation, or volunteering, there are many ways to support 
          the work of St. Joseph Province and make a difference in the lives of those we serve.
        </p>
        <div class="flex flex-wrap justify-center gap-4">
          <RouterLink to="/contact" class="btn-primary bg-white text-royal-blue hover:bg-gold hover:text-white">
            Get in Touch
            <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3" />
            </svg>
          </RouterLink>
          <RouterLink to="/ministries" class="px-8 py-3 border-2 border-white text-white font-medium rounded-lg transition-all duration-300 hover:bg-white hover:text-royal-blue">
            Explore Our Work
          </RouterLink>
        </div>
      </div>
    </div>
    
    <!-- Gold Bottom Border -->
    <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
  </section>
</template>

<script setup lang="ts">
// CTA Section component
</script>
