import { ref } from 'vue'
import axios from 'axios'
import { useToastStore } from '@/stores/toast'
import type {
  TeamMember, Brother, Obituary, Ministry, News,
  Resource, ContactMessage, FAQ, Quote, HeroSlide,
  HistoryEvent, SiteStats, SiteInfo, AboutPageData,
  HolyPerson
} from '@/types'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

const CACHE_TTL_MS = 60_000
const responseCache = new Map<string, { data: unknown; expiresAt: number }>()
const inFlightRequests = new Map<string, Promise<unknown>>()

export function useApi() {
  const loading = ref(false)
  const error = ref<string | null>(null)
  const toast = useToastStore()

  /**
   * Universal request handler with GET caching & in-flight deduplication
   */
  const request = async <T>(
    method: 'get' | 'post' | 'put' | 'delete',
    url: string,
    data?: any,
    params?: any,
    silent: boolean = false
  ): Promise<T | any> => {
    const cacheKey = method === 'get' ? `${url}:${JSON.stringify(params || {})}` : ''

    if (cacheKey) {
      const cached = responseCache.get(cacheKey)
      if (cached && cached.expiresAt > Date.now()) {
        return cached.data as T
      }
      const pending = inFlightRequests.get(cacheKey)
      if (pending) {
        return pending as Promise<T>
      }
    }

    if (!silent) {
      loading.value = true
      error.value = null
    }

    const reqPromise = api({ method, url, data, params })
      .then((response) => {
        if (cacheKey) {
          responseCache.set(cacheKey, {
            data: response.data,
            expiresAt: Date.now() + CACHE_TTL_MS,
          })
        }
        return response.data
      })
      .catch((err: any) => {
        const errorMessage = axios.isAxiosError(err)
          ? err.response?.data?.detail || err.response?.data?.error || err.message
          : 'An unexpected error occurred'

        if (!silent) {
          error.value = errorMessage
          toast.error(errorMessage)
          console.error(`API Error [${url}]:`, errorMessage)
        }
        throw err
      })
      .finally(() => {
        if (cacheKey) {
          inFlightRequests.delete(cacheKey)
        }
        if (!silent) {
          loading.value = false
        }
      })

    if (cacheKey) {
      inFlightRequests.set(cacheKey, reqPromise)
    }

    return reqPromise
  }

  // --- API Methods ---

  // Team Members
  const getTeamMembers = async (): Promise<TeamMember[]> => {
    const data = await request<any>('get', '/team/')
    return data.results || data
  }

  // Brothers
  const getBrothers = async (search?: string): Promise<Brother[]> => {
    const data = await request<any>('get', '/brothers/', null, search ? { search } : {})
    return data.results || data
  }

  const getBrothersByLetter = async (): Promise<Record<string, Brother[]>> => {
    return request('get', '/brothers/by_letter/')
  }

  const getBrotherLetters = async (): Promise<string[]> => {
    try {
      return await request('get', '/brothers/letters/', null, null, true)
    } catch {
      return []
    }
  }

  // Obituaries
  const getObituaries = async (): Promise<Obituary[]> => {
    const data = await request<any>('get', '/obituaries/')
    return data.results || data
  }

  const getObituary = async (id: string | number): Promise<Obituary | null> => {
    try {
      return await request('get', `/obituaries/${id}/`)
    } catch {
      return null
    }
  }

  // Ministries
  const getMinistries = async (category?: string): Promise<Ministry[]> => {
    const data = await request<any>('get', '/ministries/', null, category ? { category } : {})
    return data.results || data
  }

  const getMinistry = async (slug: string): Promise<Ministry | null> => {
    try {
      return await request('get', `/ministries/${slug}/`)
    } catch {
      return null
    }
  }

  const getMinistryCategories = async (): Promise<{ key: string, label: string }[]> => {
    try {
      return await request('get', '/ministries/categories/', null, null, true)
    } catch {
      return []
    }
  }

  // News
  const getNews = async (category?: string): Promise<News[]> => {
    const data = await request<any>('get', '/news/', null, category ? { category } : {})
    return data.results || data
  }

  const getNewsPaginated = async (page: number = 1, search?: string, category?: string) => {
    return request<{ count: number, next: string | null, previous: string | null, results: News[] }>(
      'get',
      '/news/',
      null,
      { page, search, category }
    )
  }

  const getNewsBySlug = async (slug: string): Promise<News | null> => {
    try {
      return await request('get', `/news/${slug}/`)
    } catch {
      return null
    }
  }

  const getFeaturedNews = async (): Promise<News[]> => {
    try {
      return await request('get', '/news/featured/', null, null, true)
    } catch {
      return []
    }
  }

  const getLatestNews = async (count: number = 6): Promise<News[]> => {
    try {
      return await request('get', '/news/latest/', null, { count }, true)
    } catch {
      return []
    }
  }

  // Resources
  const getResources = async (category?: string): Promise<Resource[]> => {
    const data = await request<any>('get', '/resources/', null, category ? { category } : {})
    return data.results || data
  }

  const getResourceCategories = async (): Promise<{ key: string, label: string }[]> => {
    try {
      return await request('get', '/resources/categories/', null, null, true)
    } catch {
      return []
    }
  }

  const trackDownload = async (id: number): Promise<number | null> => {
    try {
      const data = await request<any>('post', `/resources/${id}/download/`, null, null, true)
      return data.download_count
    } catch {
      return null
    }
  }

  // Contact
  const sendContactMessage = async (message: ContactMessage): Promise<boolean> => {
    try {
      await request('post', '/contact/', message)
      return true
    } catch {
      return false
    }
  }

  // FAQs
  const getFAQs = async (): Promise<FAQ[]> => {
    try {
      const data = await request<any>('get', '/faqs/', null, null, true)
      return data.results || data
    } catch {
      return []
    }
  }

  // Quotes
  const getQuotes = async (): Promise<Quote[]> => {
    try {
      const data = await request<any>('get', '/quotes/', null, null, true)
      return data.results || data
    } catch {
      return []
    }
  }

  // Hero Slides
  const getHeroSlides = async (): Promise<HeroSlide[]> => {
    try {
      const data = await request<any>('get', '/hero-slides/', null, null, true)
      return data.results || data
    } catch {
      return []
    }
  }

  // History Events
  const getHistoryEvents = async (): Promise<HistoryEvent[]> => {
    try {
      const data = await request<any>('get', '/history/', null, null, true)
      return data.results || data
    } catch {
      return []
    }
  }

  const getHolyPersonsGrouped = async () => {
    return request('get', '/holy-persons/by_title/')
  }

  const getHolyPersonBySlug = async (slug: string): Promise<HolyPerson | null> => {
    try {
      return await request<HolyPerson>('get', `/holy-persons/${slug}/`)
    } catch {
      return null
    }
  }

  // Stats
  const getStats = async (): Promise<SiteStats> => {
    try {
      return await request('get', '/stats/', null, null, true)
    } catch {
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
      return await request('get', '/site-info/', null, null, true)
    } catch {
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

  // About Page Config
  const getAboutPageConfig = async (): Promise<AboutPageData | null> => {
    try {
      return await request('get', '/about-page-config/', null, null, true)
    } catch {
      return null
    }
  }

  return {
    loading,
    error,
    getTeamMembers,
    getBrothers,
    getObituaries,
    getObituary,
    getBrothersByLetter,
    getBrotherLetters,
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
    getAboutPageConfig,
  }
}
