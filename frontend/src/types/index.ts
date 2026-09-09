// Student profile types
export interface StudentProfile {
  name: string
  age: number
  gender: 'male' | 'female' | 'other'
  district: string
  annualIncome: number
  courseType: string
  institutionType: 'government' | 'private' | 'aided' | 'deemed'
  yearOfStudy: number
  governmentSchool: boolean
  firstGraduate: boolean
  community: 'OC' | 'BC' | 'MBC' | 'SC' | 'ST' | 'OBC' | 'EBC' | 'DNT'
  disability: boolean
  marksObtained?: number
}

// Scholarship scheme types
export interface ScholarshipScheme {
  schemeId: string
  name: string
  authority: string
  benefitType: 'STIPEND' | 'TUITION_WAIVER' | 'FULL_BENEFIT'
  benefitValue: number
  category: string
  level: 'School' | 'Diploma' | 'Degree' | 'Post-Degree'
  eligibility: Record<string, any>
  conflictsWith: string[]
  documents: string[]
  portal: string
  applicationDeadline: string
}

// Eligibility result
export interface EligibilityResult {
  schemeId: string
  schemeName: string
  isEligible: boolean
  reason?: string
  missingDocuments?: string[]
}

// Recommended package
export interface RecommendedPackage {
  totalBenefit: number
  schemes: ScholarshipScheme[]
  conflicts: Array<{
    scheme1: string
    scheme2: string
    reason: string
  }>
  explanation: string
}

// Chat message
export interface ChatMessage {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: Date
  actions?: Array<{
    type: 'navigate' | 'fill_form' | 'download' | 'open_link'
    target?: string
    label: string
  }>
}

// Session
export interface Session {
  session_id: string
  created_at: string
  student_profile: StudentProfile | null
  matched_schemes: EligibilityResult[]
  recommended_package: RecommendedPackage | null
  conversation_history: ChatMessage[]
}

// Demo persona
export interface DemoPersona {
  id: string
  name: string
  profile: StudentProfile
  expectedSchemes: string[]
  description: string
}
