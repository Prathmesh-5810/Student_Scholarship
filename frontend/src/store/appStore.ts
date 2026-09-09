import { create } from 'zustand'

export interface StudentProfile {
  name: string
  age: number
  gender: 'male' | 'female' | 'other'
  district: string
  annualIncome: number
  courseType: string
  institutionType: 'government' | 'private' | 'aided'
  yearOfStudy: number
  governmentSchool: boolean
  firstGraduate: boolean
  community: string
  disability: boolean
}

export interface Scheme {
  schemeId: string
  name: string
  benefitType: 'TUITION_WAIVER' | 'STIPEND'
  benefitValue: number
  eligible: boolean
  reason: string
}

export interface ConflictInfo {
  scheme1: string
  scheme2: string
  reason: string
}

export interface AppState {
  // Profile
  studentProfile: Partial<StudentProfile>
  setStudentProfile: (profile: Partial<StudentProfile>) => void

  // Results
  matchedSchemes: Scheme[]
  setMatchedSchemes: (schemes: Scheme[]) => void

  // Conflicts
  conflicts: ConflictInfo[]
  setConflicts: (conflicts: ConflictInfo[]) => void

  // Best Package
  recommendedPackage: Scheme[]
  totalBenefit: number
  setRecommendedPackage: (schemes: Scheme[], total: number) => void

  // UI
  currentPage: string
  setCurrentPage: (page: string) => void

  // Language
  language: 'en' | 'ta'
  setLanguage: (lang: 'en' | 'ta') => void

  // Demo
  demoActive: boolean
  activeDemoPersona: string | null
  setDemoMode: (active: boolean, persona?: string) => void

  // Session
  sessionId: string | null
  setSessionId: (id: string) => void

  // AI
  conversationHistory: Array<{ role: 'user' | 'assistant'; content: string }>
  addToConversation: (role: 'user' | 'assistant', content: string) => void
  clearConversation: () => void
}

export const useAppStore = create<AppState>((set) => ({
  studentProfile: {},
  setStudentProfile: (profile) => set({ studentProfile: profile }),

  matchedSchemes: [],
  setMatchedSchemes: (schemes) => set({ matchedSchemes: schemes }),

  conflicts: [],
  setConflicts: (conflicts) => set({ conflicts }),

  recommendedPackage: [],
  totalBenefit: 0,
  setRecommendedPackage: (schemes, total) => set({ recommendedPackage: schemes, totalBenefit: total }),

  currentPage: 'landing',
  setCurrentPage: (page) => set({ currentPage: page }),

  language: 'en',
  setLanguage: (lang) => set({ language: lang }),

  demoActive: false,
  activeDemoPersona: null,
  setDemoMode: (active, persona) => set({ demoActive: active, activeDemoPersona: persona || null }),

  sessionId: null,
  setSessionId: (id) => set({ sessionId: id }),

  conversationHistory: [],
  addToConversation: (role, content) =>
    set((state) => ({
      conversationHistory: [...state.conversationHistory, { role, content }]
    })),
  clearConversation: () => set({ conversationHistory: [] }),
}))
