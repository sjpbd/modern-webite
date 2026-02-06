import { ref } from 'vue'
import axios from 'axios'
import type {
  TeamMember, Brother, Obituary, Ministry, News,
  Resource, ContactMessage, FAQ, Quote, HeroSlide,
  HistoryEvent, SiteStats, SiteInfo
} from '@/types'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export function useApi() {
  const loading = ref(false)
  const error = ref<string | null>(null)

  const handleError = (err: unknown) => {
    if (axios.isAxiosError(err)) {
      error.value = err.response?.data?.detail || err.message
    } else {
      error.value = 'An unexpected error occurred'
    }
    loading.value = false
  }

  // Team Members
  const getTeamMembers = async (): Promise<TeamMember[]> => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/team/')
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  // Brothers
  const getBrothers = async (search?: string): Promise<Brother[]> => {
    loading.value = true
    error.value = null
    try {
      const params = search ? { search } : {}
      const response = await api.get('/brothers/', { params })
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  const getBrothersByLetter = async (): Promise<Record<string, Brother[]>> => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/brothers/by_letter/')
      return response.data
    } catch (err) {
      handleError(err)
      return {}
    } finally {
      loading.value = false
    }
  }

  const getBrotherLetters = async (): Promise<string[]> => {
    try {
      const response = await api.get('/brothers/letters/')
      return response.data
    } catch (err) {
      return []
    }
  }

  // Obituaries
  const getObituaries = async (): Promise<Obituary[]> => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get('/obituaries/')
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  // Ministries
  const getMinistries = async (category?: string): Promise<Ministry[]> => {
    loading.value = true
    error.value = null
    try {
      const params = category ? { category } : {}
      const response = await api.get('/ministries/', { params })
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  const getMinistry = async (slug: string): Promise<Ministry | null> => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/ministries/${slug}/`)
      return response.data
    } catch (err) {
      handleError(err)
      return null
    } finally {
      loading.value = false
    }
  }

  const getMinistryCategories = async (): Promise<{ key: string, label: string }[]> => {
    try {
      const response = await api.get('/ministries/categories/')
      return response.data
    } catch (err) {
      return []
    }
  }

  // News
  const getNews = async (category?: string): Promise<News[]> => {
    loading.value = true
    error.value = null
    try {
      const params = category ? { category } : {}
      const response = await api.get('/news/', { params })
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  const getNewsPaginated = async (page: number = 1, search?: string, category?: string): Promise<{ count: number, next: string | null, previous: string | null, results: News[] }> => {
    loading.value = true
    error.value = null
    try {
      const params: any = { page }
      if (search) params.search = search
      if (category) params.category = category

      const response = await api.get('/news/', { params })
      return response.data
    } catch (err) {
      handleError(err)
      return { count: 0, next: null, previous: null, results: [] }
    } finally {
      loading.value = false
    }
  }

  const getNewsBySlug = async (slug: string): Promise<News | null> => {
    loading.value = true
    error.value = null
    try {
      const response = await api.get(`/news/${slug}/`)
      return response.data
    } catch (err) {
      handleError(err)
      return null
    } finally {
      loading.value = false
    }
  }

  const getFeaturedNews = async (): Promise<News[]> => {
    try {
      const response = await api.get('/news/featured/')
      return response.data
    } catch (err) {
      return []
    }
  }

  const getLatestNews = async (count: number = 6): Promise<News[]> => {
    try {
      const response = await api.get('/news/latest/', { params: { count } })
      return response.data
    } catch (err) {
      return []
    }
  }

  // Resources
  const getResources = async (category?: string): Promise<Resource[]> => {
    loading.value = true
    error.value = null
    try {
      const params = category ? { category } : {}
      const response = await api.get('/resources/', { params })
      return response.data.results || response.data
    } catch (err) {
      handleError(err)
      return []
    } finally {
      loading.value = false
    }
  }

  const getResourceCategories = async (): Promise<{ key: string, label: string }[]> => {
    try {
      const response = await api.get('/resources/categories/')
      return response.data
    } catch (err) {
      return []
    }
  }

  const trackDownload = async (id: number): Promise<number | null> => {
    try {
      const response = await api.post(`/resources/${id}/download/`)
      return response.data.download_count
    } catch (err) {
      return null
    }
  }

  // Contact
  const sendContactMessage = async (message: ContactMessage): Promise<boolean> => {
    loading.value = true
    error.value = null
    try {
      await api.post('/contact/', message)
      return true
    } catch (err) {
      handleError(err)
      return false
    } finally {
      loading.value = false
    }
  }

  // FAQs
  const getFAQs = async (): Promise<FAQ[]> => {
    try {
      const response = await api.get('/faqs/')
      return response.data.results || response.data
    } catch (err) {
      return []
    }
  }

  // Quotes
  const getQuotes = async (): Promise<Quote[]> => {
    try {
      const response = await api.get('/quotes/')
      return response.data.results || response.data
    } catch (err) {
      return []
    }
  }

  // Hero Slides
  const getHeroSlides = async (): Promise<HeroSlide[]> => {
    try {
      const response = await api.get('/hero-slides/')
      return response.data.results || response.data
    } catch (err) {
      return []
    }
  }

  // History Events
  const getHistoryEvents = async (): Promise<HistoryEvent[]> => {
    try {
      const response = await api.get('/history/')
      return response.data.results || response.data
    } catch (err) {
      return []
    }
  }

  const getHolyPersonsGrouped = async () => {
    const response = await api.get('/holy-persons/by_title/')
    return response.data
  }

  const getHolyPersonBySlug = async (slug: string) => {
    const response = await api.get(`/holy-persons/${slug}/`)
    return response.data
  }

  // Stats
  const getStats = async (): Promise<SiteStats> => {
    try {
      const response = await api.get('/stats/')
      return response.data
    } catch (err) {
      return {
        brothers_count: 0,
        ministries_count: 0,
        schools_count: 0,
        years_of_service: 0,
      }
    }
  }

  // Site Info
  const getSiteInfo = async (): Promise<SiteInfo> => {
    try {
      const response = await api.get('/site-info/')
      return response.data
    } catch (err) {
      return {
        site_name: 'St. Joseph Province, Bangladesh',
        site_tagline: 'A community of faith, service, and education',
        address: '97 Asad Avenue, Mohammadpur, Dhaka-1207, Bangladesh',
        phone: '+880-2-XXXX-XXXX',
        email: 'info@stjosephprovince.org',
        facebook_url: 'https://facebook.com/stjosephprovince',
        youtube_url: 'https://youtube.com/stjosephprovince',
      }
    }
  }

  return {
    loading,
    error,
    getTeamMembers,
    getBrothers,
    getBrothersByLetter,
    getBrotherLetters,
    getObituaries,
    getMinistries,
    getMinistry,
    getMinistryCategories,
    getNews,
    getNewsPaginated,
    getNewsBySlug,
    getFeaturedNews,
    getLatestNews,
    getResources,
    getResourceCategories,
    trackDownload,
    sendContactMessage,
    getFAQs,
    getQuotes,
    getHeroSlides,
    getHistoryEvents,
    getHolyPersonsGrouped,
    getHolyPersonBySlug,
    getStats,
    getSiteInfo,
  }
}
