<template>
  <section class="relative h-[250px] sm:h-[350px] md:h-[450px] flex items-center overflow-hidden">
    <!-- Background Image -->
    <div class="absolute inset-0">
      <img
        :src="image"
        :alt="title"
        class="w-full h-full object-cover"
        :class="objectPosition || 'object-center'"
      />
      <div class="absolute inset-0 bg-gradient-to-r from-navy/90 via-navy/70 to-navy/50"></div>
    </div>
    
    <!-- Decorative Pattern -->
    <div class="absolute inset-0 opacity-5" style="background-image: url('data:image/svg+xml,%3Csvg width=\'60\' height=\'60\' viewBox=\'0 0 60 60\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cg fill=\'none\' fill-rule=\'evenodd\'%3E%3Cg fill=\'%23d4af37\' fill-opacity=\'1\'%3E%3Cpath d=\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E');"></div>
    
    <!-- Floating Decorations -->
    <div class="absolute inset-0 pointer-events-none">
      <div class="absolute top-20 right-20 text-gold/20 text-4xl animate-float">✝</div>
      <div class="absolute bottom-20 left-20 text-gold/10 text-3xl animate-float" style="animation-delay: 1s;">✝</div>
    </div>

    <!-- Gold Top Border -->
    <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>

    <!-- Content -->
    <div class="container-custom relative z-10">
      <div class="max-w-4xl">
        <!-- Gold Line Accent -->
        <div class="w-20 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full mb-6"></div>
        
        <h1 class="text-4xl md:text-5xl lg:text-6xl font-accent font-bold text-white mb-4 drop-shadow-lg md:whitespace-nowrap">
          {{ title }}
        </h1>
        <p v-if="subtitle" class="text-lg md:text-xl text-white/90 font-light md:whitespace-nowrap">
          {{ subtitle }}
        </p>
      </div>
    </div>
    
    <!-- Gold Bottom Border -->
    <div class="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
  </section>
</template>

<script setup lang="ts">
defineProps<{
  title: string
  subtitle?: string
  image: string
  objectPosition?: string
}>()
</script>
