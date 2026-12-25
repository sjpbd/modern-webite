export interface TeamMember {
  id: number
  name: string
  role: string
  role_display: string
  custom_role?: string
  image?: string
  bio?: string
  email?: string
  phone?: string
  order: number
}

export interface Brother {
  id: number
  name: string
  image?: string
  date_of_birth?: string
  date_of_profession?: string
  current_ministry?: string
  location?: string
  bio?: string
  phone?: string
  email?: string
  order: number
  first_letter: string
}

export interface Obituary {
  id: number
  name: string
  image?: string
  date_of_birth?: string
  date_of_death: string
  date_of_profession?: string
  years_of_service?: number
  biography: string
  quote?: string
}

export interface Ministry {
  id: number
  name: string
  slug: string
  category: number | string
  category_display: string
  category_slug?: string
  image?: string
  description: string
  location?: string
  district?: string
  latitude?: number
  longitude?: number
  contact_person?: string
  contact_email?: string
  contact_phone?: string
  website?: string
}

export interface NewsImage {
  id: number
  image_url: string
  caption?: string
  order: number
}

export interface News {
  id: number
  title: string
  slug: string
  excerpt?: string
  content: string
  image?: string
  author?: string
  is_featured: boolean
  published_date?: string
  created_at: string
  gallery_images?: NewsImage[]
}

export interface Resource {
  id: number
  title: string
  category: string
  category_display: string
  description?: string
  file?: string
  file_url?: string
  thumbnail?: string
  file_size?: string
  download_count: number
  created_at: string
}

export interface ContactMessage {
  id?: number
  name: string
  email: string
  phone?: string
  subject: string
  message: string
  created_at?: string
}

export interface FAQ {
  id: number
  question: string
  answer: string
  order: number
}

export interface Quote {
  id: number
  text: string
  author: string
  author_title?: string
}

export interface HeroSlide {
  id: number
  title: string
  subtitle?: string
  media_type?: 'image' | 'video' | 'youtube'
  image?: string
  image_url?: string
  video?: string
  video_url?: string
  youtube_url?: string
  youtube_embed_id?: string
  button_text?: string
  button_link?: string
}

export interface HistoryEvent {
  id: number
  year: number
  title: string
  description: string
  image?: string
}

export interface SiteStats {
  brothers_count: number
  ministries_count: number
  schools_count: number
  years_of_service: number
}

export interface SiteInfo {
  site_name: string
  site_tagline?: string
  logo?: string
  favicon?: string
  address?: string
  phone?: string
  email?: string
  facebook_url?: string
  youtube_url?: string
  footer_text?: string
  provincial_name?: string
  provincial_message?: string
  provincial_image?: string
  provincial_image_url?: string
}

export interface AboutGalleryImage {
  id: number
  image_url: string
  caption?: string
  order: number
}

export interface AboutPageData {
  mission_title: string
  mission_text: string
  vision_title: string
  vision_text: string
  values_title: string
  values_text: string
  image1?: string
  image2?: string
  image1_url?: string
  image2_url?: string
  home_gallery?: AboutGalleryImage[]
}

export interface HolyPerson {
  id: number
  name: string
  slug: string
  title: string
  image?: string
  short_description?: string
  biography: string
}
