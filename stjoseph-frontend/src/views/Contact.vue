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
          <div>
            <span class="text-gold font-medium text-sm uppercase tracking-wider mb-4 block">
              Send a Message
            </span>
            <h2 class="section-title mb-6 relative">
              Get in Touch
              <span class="absolute -bottom-2 left-0 w-24 h-1 bg-gradient-to-r from-gold to-gold-light rounded-full"></span>
            </h2>
            <p class="text-body/80 mb-8">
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
                    class="w-full px-4 py-3 rounded-xl border border-gold/30 bg-white focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all"
                    placeholder="John Doe"
                  />
                </div>
                <div>
                  <label class="block text-sm font-medium text-navy mb-2">Email Address *</label>
                  <input
                    v-model="form.email"
                    type="email"
                    required
                    class="w-full px-4 py-3 rounded-xl border border-gold/30 bg-white focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all"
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
                    class="w-full px-4 py-3 rounded-xl border border-gold/30 bg-white focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all"
                    placeholder="+880 1XXX XXXXXX"
                  />
                </div>
                <div>
                  <label class="block text-sm font-medium text-navy mb-2">Subject *</label>
                  <input
                    v-model="form.subject"
                    type="text"
                    required
                    class="w-full px-4 py-3 rounded-xl border border-gold/30 bg-white focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all"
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
                  class="w-full px-4 py-3 rounded-xl border border-gold/30 bg-white focus:border-gold focus:ring-2 focus:ring-gold/20 outline-none transition-all resize-none"
                  placeholder="Write your message here..."
                />
              </div>

              <button
                type="submit"
                :disabled="isSubmitting"
                class="btn-primary w-full sm:w-auto disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <span v-if="isSubmitting">Sending...</span>
                <span v-else>Send Message</span>
                <svg v-if="!isSubmitting" class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                </svg>
                <svg v-else class="w-5 h-5 ml-2 animate-spin" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" />
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                </svg>
              </button>
            </form>

            <!-- Success Message -->
            <Transition
              enter-active-class="transition-all duration-300 ease-out"
              enter-from-class="opacity-0 translate-y-4"
              enter-to-class="opacity-100 translate-y-0"
              leave-active-class="transition-all duration-200 ease-in"
              leave-from-class="opacity-100 translate-y-0"
              leave-to-class="opacity-0 translate-y-4"
            >
              <div v-if="showSuccess" class="mt-6 p-4 bg-green-50 border border-green-200 rounded-xl">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-full bg-green-100 flex items-center justify-center flex-shrink-0">
                    <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
                    </svg>
                  </div>
                  <div>
                    <h4 class="font-medium text-green-800">Message Sent!</h4>
                    <p class="text-sm text-green-600">Thank you for reaching out. We'll get back to you soon.</p>
                  </div>
                </div>
              </div>
            </Transition>
          </div>

          <!-- Contact Info -->
          <div>
            <div class="bg-white rounded-2xl shadow-royal p-8 mb-8 border border-gold/20">
              <h3 class="font-display font-bold text-xl text-navy mb-6 flex items-center gap-2">
                <span class="w-10 h-10 rounded-full bg-gold/20 flex items-center justify-center">
                  <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                  </svg>
                </span>
                Contact Information
              </h3>
              <div class="space-y-6">
                <div class="flex items-start gap-4">
                  <div class="w-12 h-12 rounded-xl bg-gold/10 flex items-center justify-center flex-shrink-0">
                    <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                    </svg>
                  </div>
                  <div>
                    <h4 class="font-medium text-navy mb-1">Address</h4>
                    <p class="text-body/70">
                      97 Asad Avenue, Mohammadpur<br>
                      Dhaka-1207, Bangladesh
                    </p>
                  </div>
                </div>

                <div class="flex items-start gap-4">
                  <div class="w-12 h-12 rounded-xl bg-gold/10 flex items-center justify-center flex-shrink-0">
                    <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                    </svg>
                  </div>
                  <div>
                    <h4 class="font-medium text-navy mb-1">Email</h4>
                    <a href="mailto:info@stjosephprovince.org" class="text-body/70 hover:text-gold transition-colors">
                      info@stjosephprovince.org
                    </a>
                  </div>
                </div>

                <div class="flex items-start gap-4">
                  <div class="w-12 h-12 rounded-xl bg-gold/10 flex items-center justify-center flex-shrink-0">
                    <svg class="w-6 h-6 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
                    </svg>
                  </div>
                  <div>
                    <h4 class="font-medium text-navy mb-1">Phone</h4>
                    <a href="tel:+8802XXXXXXX" class="text-body/70 hover:text-gold transition-colors">
                      +880-2-XXXX-XXXX
                    </a>
                  </div>
                </div>
              </div>
            </div>

            <!-- Social Links -->
            <div class="bg-white rounded-2xl shadow-royal p-8 border border-gold/20">
              <h3 class="font-display font-bold text-xl text-navy mb-6 flex items-center gap-2">
                <span class="w-10 h-10 rounded-full bg-gold/20 flex items-center justify-center">
                  <svg class="w-5 h-5 text-gold" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8h2a2 2 0 012 2v6a2 2 0 01-2 2h-2v4l-4-4H9a1.994 1.994 0 01-1.414-.586m0 0L11 14h4a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2v4l.586-.586z" />
                  </svg>
                </span>
                Follow Us
              </h3>
              <div class="flex gap-4">
                <a
                  href="https://facebook.com"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="w-14 h-14 rounded-xl bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-all duration-300 hover:scale-110"
                >
                  <svg class="w-7 h-7" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                  </svg>
                </a>
                <a
                  href="https://youtube.com"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="w-14 h-14 rounded-xl bg-gold/10 flex items-center justify-center text-gold hover:bg-gold hover:text-white transition-all duration-300 hover:scale-110"
                >
                  <svg class="w-7 h-7" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/>
                  </svg>
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useApi } from '@/composables/useApi'
import PageHeader from '@/components/PageHeader.vue'
import type { ContactMessage } from '@/types'

const { sendContactMessage } = useApi()

const form = ref<ContactMessage>({
  name: '',
  email: '',
  phone: '',
  subject: '',
  message: '',
})

const isSubmitting = ref(false)
const showSuccess = ref(false)

const submitForm = async () => {
  isSubmitting.value = true
  const success = await sendContactMessage(form.value)
  isSubmitting.value = false
  
  if (success) {
    showSuccess.value = true
    form.value = {
      name: '',
      email: '',
      phone: '',
      subject: '',
      message: '',
    }
    setTimeout(() => {
      showSuccess.value = false
    }, 5000)
  }
}
</script>
