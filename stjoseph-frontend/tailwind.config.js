/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Primary Colors - Blue-Gold-Navy Scheme
        'royal-blue': '#1e3a8a',
        'royal-blue-dark': '#1e40af',
        'royal-blue-light': '#3b82f6',
        'navy': '#0f172a',
        'navy-light': '#1e293b',
        
        // Gold Accent Colors
        'gold': '#d4af37',
        'gold-light': '#f4e4bc',
        'gold-dark': '#b8941f',
        'gold-shimmer': '#f9d71c',
        
        // Supporting Colors
        'sky-blue': '#3b82f6',
        'light-blue': '#dbeafe',
        'cream': '#faf8f5',
        'cream-dark': '#f5f0e8',
        
        // Legacy aliases for compatibility
        'primary': '#d4af37',
        'primary-dark': '#b8941f',
        'title': '#0f172a',
        'body': '#334155',
        'background': '#faf8f5',
        'border': 'rgba(30, 58, 138, 0.1)',
      },
      fontFamily: {
        display: ['Lora', 'serif'],
        body: ['Roboto', 'sans-serif'],
        accent: ['Playfair Display', 'serif'],
      },
      animation: {
        'fade-in': 'fadeIn 0.6s ease-out forwards',
        'fade-in-up': 'fadeInUp 0.6s ease-out forwards',
        'slide-up': 'slideUp 0.6s ease-out forwards',
        'slide-down': 'slideDown 0.6s ease-out forwards',
        'scale-in': 'scaleIn 0.6s ease-out forwards',
        'float': 'float 3s ease-in-out infinite',
        'shimmer': 'shimmer 3s linear infinite',
        'pulse-glow': 'pulseGlow 2s ease-in-out infinite',
        'spin-slow': 'spin 8s linear infinite',
        'bounce-slow': 'bounce 2s ease-in-out infinite',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        fadeInUp: {
          '0%': { opacity: '0', transform: 'translateY(30px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        slideUp: {
          '0%': { opacity: '0', transform: 'translateY(30px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        slideDown: {
          '0%': { opacity: '0', transform: 'translateY(-30px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        scaleIn: {
          '0%': { opacity: '0', transform: 'scale(0.9)' },
          '100%': { opacity: '1', transform: 'scale(1)' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        shimmer: {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
        pulseGlow: {
          '0%, 100%': { boxShadow: '0 0 20px rgba(212, 175, 55, 0.3)' },
          '50%': { boxShadow: '0 0 40px rgba(212, 175, 55, 0.6)' },
        },
      },
      backgroundImage: {
        'gradient-royal': 'linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #1e40af 100%)',
        'gradient-gold': 'linear-gradient(135deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%)',
        'gradient-blue-gold': 'linear-gradient(90deg, #1e3a8a 0%, #d4af37 100%)',
        'shimmer-gold': 'linear-gradient(90deg, #d4af37 0%, #f4e4bc 50%, #d4af37 100%)',
      },
      boxShadow: {
        'royal': '0 10px 40px rgba(30, 58, 138, 0.2)',
        'gold': '0 10px 40px rgba(212, 175, 55, 0.3)',
        'gold-lg': '0 20px 60px rgba(212, 175, 55, 0.4)',
        'card': '0 4px 6px rgba(0, 0, 0, 0.1), 0 0 0 1px rgba(212, 175, 55, 0.1)',
        'card-hover': '0 20px 40px rgba(0, 0, 0, 0.15), 0 0 0 2px rgba(212, 175, 55, 0.3), 0 0 30px rgba(212, 175, 55, 0.2)',
      },
    },
  },
  plugins: [],
}
