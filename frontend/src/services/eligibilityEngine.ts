import { StudentProfile, ScholarshipScheme, EligibilityResult } from '../types'
import { SCHEMES_DATABASE } from './demoData'

export class EligibilityEngine {
  private schemes: ScholarshipScheme[]

  constructor(schemes: ScholarshipScheme[] = SCHEMES_DATABASE) {
    this.schemes = schemes
  }

  /**
   * Evaluate a student against all schemes
   */
  evaluateStudent(profile: StudentProfile): EligibilityResult[] {
    return this.schemes.map(scheme => this.evaluateScheme(profile, scheme))
  }

  /**
   * Evaluate a student against a single scheme
   */
  private evaluateScheme(profile: StudentProfile, scheme: ScholarshipScheme): EligibilityResult {
    const eligibility = scheme.eligibility

    // Check each eligibility criterion
    const checks = {
      community: this.checkCommunity(profile.community, eligibility.community),
      income: this.checkIncome(profile.annualIncome, eligibility.annualIncome),
      marks: this.checkMarks(profile.marksObtained, eligibility.minMarks),
      gender: this.checkGender(profile.gender, eligibility.gender),
      age: this.checkAge(profile.age, eligibility.maxAge),
      firstGraduate: this.checkFirstGraduate(profile.firstGraduate, eligibility.firstGraduate),
      governmentSchool: this.checkGovernmentSchool(profile.governmentSchool, eligibility.governmentSchool),
      disability: this.checkDisability(profile.disability, eligibility.disability),
      courseType: this.checkCourseType(profile.courseType, eligibility.courseType),
      institutionType: this.checkInstitutionType(profile.institutionType, eligibility.institutionType),
    }

    // Filter out null checks (not applicable)
    const applicableChecks = Object.entries(checks).filter(([_, result]) => result !== null)

    // Check if all applicable criteria pass
    const isEligible = applicableChecks.every(([_, result]) => result === true)

    // Find missing documents if not eligible
    const missingDocuments = !isEligible ? this.getMissingDocuments(profile, scheme) : []

    // Generate reason
    const reason = this.generateReason(profile, scheme, checks)

    return {
      schemeId: scheme.schemeId,
      schemeName: scheme.name,
      isEligible,
      reason,
      missingDocuments: missingDocuments.length > 0 ? missingDocuments : undefined,
    }
  }

  // Eligibility check functions
  private checkCommunity(
    studentCommunity: string,
    requiredCommunities?: string[]
  ): boolean | null {
    if (!requiredCommunities) return null
    return requiredCommunities.includes(studentCommunity)
  }

  private checkIncome(studentIncome: number, maxIncome?: number): boolean | null {
    if (maxIncome === undefined) return null
    return studentIncome <= maxIncome
  }

  private checkMarks(studentMarks?: number, minMarks?: number): boolean | null {
    if (minMarks === undefined || studentMarks === undefined) return null
    return studentMarks >= minMarks
  }

  private checkGender(studentGender: string, requiredGender?: string): boolean | null {
    if (!requiredGender) return null
    return studentGender.toLowerCase() === requiredGender.toLowerCase()
  }

  private checkAge(studentAge: number, maxAge?: number): boolean | null {
    if (maxAge === undefined) return null
    return studentAge <= maxAge
  }

  private checkFirstGraduate(isFirstGraduate: boolean, required?: boolean): boolean | null {
    if (required === undefined) return null
    return isFirstGraduate === required
  }

  private checkGovernmentSchool(
    attendedGovernmentSchool: boolean,
    required?: boolean
  ): boolean | null {
    if (required === undefined) return null
    return attendedGovernmentSchool === required
  }

  private checkDisability(hasDisability: boolean, required?: boolean): boolean | null {
    if (required === undefined) return null
    return hasDisability === required
  }

  private checkCourseType(
    studentCourseType: string,
    allowedCourses?: string[]
  ): boolean | null {
    if (!allowedCourses) return null
    return allowedCourses.some(
      course => studentCourseType.toLowerCase().includes(course.toLowerCase())
    )
  }

  private checkInstitutionType(
    studentInstitution: string,
    allowedInstitutions?: string[]
  ): boolean | null {
    if (!allowedInstitutions) return null
    return allowedInstitutions.some(
      institution =>
        studentInstitution.toLowerCase().includes(institution.toLowerCase()) ||
        institution.toLowerCase().includes(studentInstitution.toLowerCase())
    )
  }

  // Helper functions
  private getMissingDocuments(profile: StudentProfile, scheme: ScholarshipScheme): string[] {
    const missing: string[] = []

    // Community certificate
    if (scheme.eligibility.community && !profile.community) {
      missing.push('Community Certificate')
    }

    // Income certificate
    if (scheme.eligibility.annualIncome && !profile.annualIncome) {
      missing.push('Income Certificate')
    }

    // Academic records
    if (scheme.eligibility.minMarks && !profile.marksObtained) {
      missing.push('Academic Records / Mark Sheet')
    }

    // Gender certificate
    if (scheme.eligibility.gender && profile.gender === 'other') {
      missing.push('Gender Certificate')
    }

    // Disability certificate
    if (scheme.eligibility.disability && !profile.disability) {
      missing.push('UDID Certificate / Disability Certificate')
    }

    return missing
  }

  private generateReason(
    profile: StudentProfile,
    scheme: ScholarshipScheme,
    checks: Record<string, boolean | null>
  ): string {
    const failedChecks = Object.entries(checks)
      .filter(([_, result]) => result === false)
      .map(([key]) => this.getCheckLabel(key))

    if (failedChecks.length === 0) {
      return `You meet all eligibility criteria for ${scheme.name}`
    }

    return `Not eligible: ${failedChecks.join(', ')}`
  }

  private getCheckLabel(key: string): string {
    const labels: Record<string, string> = {
      community: 'Community requirement',
      income: 'Income limit',
      marks: 'Minimum marks',
      gender: 'Gender requirement',
      age: 'Age limit',
      firstGraduate: 'First generation requirement',
      governmentSchool: 'Government school requirement',
      disability: 'Disability requirement',
      courseType: 'Course type',
      institutionType: 'Institution type',
    }
    return labels[key] || key
  }

  /**
   * Get eligible schemes for a student
   */
  getEligibleSchemes(profile: StudentProfile): ScholarshipScheme[] {
    const results = this.evaluateStudent(profile)
    const eligibleIds = results.filter(r => r.isEligible).map(r => r.schemeId)
    return this.schemes.filter(s => eligibleIds.includes(s.schemeId))
  }

  /**
   * Find conflicts between schemes
   */
  findConflicts(schemeIds: string[]): Array<{ scheme1Id: string; scheme2Id: string; reason: string }> {
    const conflicts: Array<{ scheme1Id: string; scheme2Id: string; reason: string }> = []

    for (let i = 0; i < schemeIds.length; i++) {
      for (let j = i + 1; j < schemeIds.length; j++) {
        const scheme1 = this.schemes.find(s => s.schemeId === schemeIds[i])
        const scheme2 = this.schemes.find(s => s.schemeId === schemeIds[j])

        if (!scheme1 || !scheme2) continue

        // Check if they have tuition waiver conflicts
        if (
          scheme1.benefitType === 'TUITION_WAIVER' &&
          scheme2.benefitType === 'TUITION_WAIVER'
        ) {
          conflicts.push({
            scheme1Id: schemeIds[i],
            scheme2Id: schemeIds[j],
            reason: 'Both provide tuition waiver - cannot combine',
          })
          continue
        }

        // Check explicit conflicts
        if (scheme1.conflictsWith.includes(schemeIds[j])) {
          conflicts.push({
            scheme1Id: schemeIds[i],
            scheme2Id: schemeIds[j],
            reason: `${scheme1.name} conflicts with ${scheme2.name}`,
          })
        }

        if (scheme2.conflictsWith.includes(schemeIds[i])) {
          conflicts.push({
            scheme1Id: schemeIds[i],
            scheme2Id: schemeIds[j],
            reason: `${scheme2.name} conflicts with ${scheme1.name}`,
          })
        }
      }
    }

    return conflicts
  }

  /**
   * Find best compatible package (greedy optimization)
   */
  findBestPackage(
    profile: StudentProfile
  ): { schemes: ScholarshipScheme[]; totalBenefit: number; conflicts: Array<any> } {
    const eligible = this.getEligibleSchemes(profile)

    // Sort by benefit value (descending)
    const sorted = eligible.sort((a, b) => b.benefitValue - a.benefitValue)

    const selected: ScholarshipScheme[] = []
    let totalBenefit = 0

    for (const scheme of sorted) {
      const canAdd = !this.hasConflict(scheme, selected)
      if (canAdd) {
        selected.push(scheme)
        totalBenefit += scheme.benefitValue
      }
    }

    const conflicts = this.findConflicts(selected.map(s => s.schemeId))

    return {
      schemes: selected,
      totalBenefit,
      conflicts,
    }
  }

  private hasConflict(scheme: ScholarshipScheme, selectedSchemes: ScholarshipScheme[]): boolean {
    return selectedSchemes.some(
      s =>
        scheme.conflictsWith.includes(s.schemeId) ||
        s.conflictsWith.includes(scheme.schemeId) ||
        (scheme.benefitType === 'TUITION_WAIVER' && s.benefitType === 'TUITION_WAIVER')
    )
  }
}

// Export singleton instance
export const eligibilityEngine = new EligibilityEngine()
