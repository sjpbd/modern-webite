<script setup lang="ts">
import { ref } from 'vue'
import { useApi } from '@/composables/useApi'
import { useToastStore } from '@/stores/toast'
import PageHeader from '@/components/PageHeader.vue'
import ScrollReveal from '@/components/ScrollReveal.vue'
import type { ContactMessage } from '@/types'

const { sendContactMessage } = useApi()
const toast = useToastStore()

const form = ref<ContactMessage>({
  name: '',
  email: '',
  phone: '',
  subject: '',
  message: '',
})

const isSubmitting = ref(false)

const submitForm = async () => {
  isSubmitting.value = true
  try {
    const success = await sendContactMessage(form.value)
    if (success) {
      toast.success('Your message has been sent successfully!')
      form.value = {
        name: '',
        email: '',
        phone: '',
        subject: '',
        message: '',
      }
    } else {
      toast.error('Failed to send message. Please try again later.')
    }
  } catch (error) {
    toast.error('An unexpected error occurred.')
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <div>
    <!-- Page Header -->
    <PageHeader
      title="Contact Us"
      subtitle="Get in touch with St. Joseph Province. We'd love to hear from you."
      image="https://images.unsplash.com/photo-1423666639041-f56000c27a9a?w=1920"
    />

    <!-- Contact Section -->
    <section class="py-16 md:py-24 bg-cream relative overflow-hidden">
      <!-- Decorative Top Border -->
      <div class="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-transparent via-gold to-transparent"></div>
      
      <div class="container-custom relative z-10">
        <div class="grid lg:grid-cols-2 gap-12 lg:gap-20">
          <!-- Contact Form -->
          <ScrollReveal>
            <div>
              <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
                Send a Message
              </span>
              <h2 class="section-title mb-6 relative">
                Get in Touch
                <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
              </h2>
              <p class="text-body/80 mb-8 max-w-lg">
                Have a question or want to learn more about our work? Fill out the form below 
                and we'll get back to you as soon as possible.
              </p>

              <form @submit.prevent="submitForm" class="space-y-6">
                <div class="grid sm:grid-cols-2 gap-6">
                  <div>
                    <label class="block text-sm font-medium text-navy mb-2">Your Name *</label>
                    <input
                      v-model="form.name"
                      type="text"
                      required
                      class="input-royal"
                      placeholder="John Doe"
                    />
                  </div>
                  <div>
                    <label class="block text-sm font-medium text-navy mb-2">Email Address *</label>
                    <input
                      v-model="form.email"
                      type="email"
                      required
                      class="input-royal"
                      placeholder="john@example.com"
                    />
                  </div>
                </div>

                <div class="grid sm:grid-cols-2 gap-6">
                  <div>
                    <label class="block text-sm font-medium text-navy mb-2">Phone Number</label>
                    <input
                      v-model="form.phone"
                      type="tel"
                      class="input-royal"
                      placeholder="+880 1XXX XXXXXX"
                    />
                  </div>
                  <div>
                    <label class="block text-sm font-medium text-navy mb-2">Subject *</label>
                    <input
                      v-model="form.subject"
                      type="text"
                      required
                      class="input-royal"
                      placeholder="How can we help?"
                    />
                  </div>
                </div>

                <div>
                  <label class="block text-sm font-medium text-navy mb-2">Message *</label>
                  <textarea
                    v-model="form.message"
                    required
                    rows="5"
                    class="input-royal resize-none"
                    placeholder="Write your message here..."
                  />
                </div>

                <button
                  type="submit"
                  :disabled="isSubmitting"
                  class="btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed group h-14"
                >
                  <span v-if="isSubmitting" class="flex items-center gap-2">
                    <svg class="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
                      <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" />
                      <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                    </svg>
                    Sending Message...
                  </span>
                  <span v-else class="flex items-center gap-2">
                    Send Message
                    <svg class="w-5 h-5 transition-transform group-hover:translate-x-1 group-hover:-translate-y-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                    </svg>
                  </span>
                </button>
              </form>
            </div>
          </ScrollReveal>

          <!-- Contact Info -->
          <ScrollReveal :delay="0.2">
            <div class="space-y-8">
              <div class="bg-white rounded-3xl shadow-royal p-10 border border-gold/10 relative overflow-hidden group">
                <!-- Background Decoration -->
                <div class="absolute top-0 right-0 w-32 h-32 bg-gold/5 rounded-bl-full transition-all duration-500 group-hover:scale-150"></div>
                
                <h3 class="font-display font-bold text-2xl text-navy mb-8 flex items-center gap-3">
                  <div class="icon-circle">
                    <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                  </div>
                  Contact Information
                </h3>
                
                <div class="space-y-8">
                  <div class="flex items-start gap-5">
                    <div class="w-12 h-12 rounded-2xl bg-gold/10 flex items-center justify-center shrink-0">
                      <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                      </svg>
                    </div>
                    <div>
                      <h4 class="font-bold text-navy mb-1 uppercase text-xs tracking-widest">Address</h4>
                      <p class="text-body/80 leading-relaxed">
                        97 Asad Avenue, Mohammadpur<br>
                        Dhaka-1207, Bangladesh
                      </p>
                    </div>
                  </div>

                  <div class="flex items-start gap-5">
                    <div class="w-12 h-12 rounded-2xl bg-gold/10 flex items-center justify-center shrink-0">
                      <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                      </svg>
                    </div>
                    <div>
                      <h4 class="font-bold text-navy mb-1 uppercase text-xs tracking-widest">Email</h4>
                      <a href="mailto:info@stjosephprovince.org" class="text-body/80 hover:text-gold transition-colors font-medium">
                        info@stjosephprovince.org
                      </a>
                    </div>
                  </div>

                  <div class="flex items-start gap-5">
                    <div class="w-12 h-12 rounded-2xl bg-gold/10 flex items-center justify-center shrink-0">
                      <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                      </svg>
                    </div>
                    <div>
                      <h4 class="font-bold text-navy mb-1 uppercase text-xs tracking-widest">Phone</h4>
                      <a href="tel:+88029119346" class="text-body/80 hover:text-gold transition-colors font-medium">
                        +880-2-9119346
                      </a>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Social Links -->
              <div class="bg-white rounded-3xl shadow-royal p-8 border border-gold/10">
                <h3 class="font-display font-bold text-xl text-navy mb-6">Follow Our Mission</h3>
                <div class="flex gap-4">
                  <a
                    href="https://facebook.com/stjosephprovince"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="w-14 h-14 rounded-2xl bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-all duration-300 hover:scale-110 shadow-sm"
                  >
                    <svg class="w-7 h-7" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                    </svg>
                  </a>
                  <a
                    href="https://youtube.com/@stjosephprovince"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="w-14 h-14 rounded-2xl bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-all duration-300 hover:scale-110 shadow-sm"
                  >
                    <svg class="w-7 h-7" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/>
                    </svg>
                  </a>
                </div>
              </div>
            </div>
          </ScrollReveal>
        </div>
      </div>
    </section>
  </div>
</template>
