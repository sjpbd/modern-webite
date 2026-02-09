import { createRouter, createWebHistory } from 'vue-router'
import Home from '@/views/Home.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Home,
    },
    {
      path: '/about',
      name: 'about',
      component: () => import('@/views/About.vue'),
    },
    {
      path: '/about/provincial-message',
      name: 'provincial-message',
      component: () => import('@/views/ProvincialMessagePage.vue'),
    },
    {
      path: '/ministries',
      name: 'ministries',
      component: () => import('@/views/Ministries.vue'),
    },
    {
      path: '/ministries/:slug',
      name: 'ministry-detail',
      component: () => import('@/views/MinistryDetail.vue'),
    },
    {
      path: '/members',
      name: 'members',
      component: () => import('@/views/Members.vue'),
    },
    {
      path: '/obituaries',
      name: 'obituaries',
      component: () => import('@/views/Obituaries.vue'),
    },
    {
      path: '/obituaries/:id',
      name: 'obituary-detail',
      component: () => import('@/views/ObituaryDetail.vue'),
    },
    {
      path: '/resources',
      name: 'resources',
      component: () => import('@/views/Resources.vue'),
    },
    {
      path: '/contact',
      name: 'contact',
      component: () => import('@/views/Contact.vue'),
    },
    {
      path: '/news',
      name: 'news-list',
      component: () => import('@/views/NewsList.vue'),
    },
    {
      path: '/news/:slug',
      name: 'news-detail',
      component: () => import('@/views/NewsDetail.vue'),
    },
    {
      path: '/holy-ones',
      name: 'holy-persons-list',
      component: () => import('@/views/HolyPersonsList.vue'),
    },
    {
      path: '/holy-ones/:slug',
      name: 'holy-person-detail',
      component: () => import('@/views/HolyPersonDetail.vue'),
    },
    {
      path: '/privacy-policy',
      name: 'privacy-policy',
      component: () => import('@/views/PrivacyPolicy.vue'),
    },
    {
      path: '/terms-of-service',
      name: 'terms-of-service',
      component: () => import('@/views/TermsOfService.vue'),
    },
  ],
  scrollBehavior() {
    return { top: 0 }
  },
})

export default router
