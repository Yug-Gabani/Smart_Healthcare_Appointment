/**
 * Maps common patient-reported issues and symptoms to clinical specialties so
 * searching by issue (e.g. "bone", "orthopedics", "heart", "skin") matches both
 * specialties and doctors cleanly across LandingPage and DoctorListingPage.
 */
export const SPECIALTY_KEYWORDS: Record<string, string[]> = {
  'General Medicine': ['general', 'fever', 'cold', 'cough', 'flu', 'infection', 'weakness', 'checkup', 'viral', 'primary'],
  Cardiology: ['cardio', 'heart', 'chest', 'bp', 'blood pressure', 'hypertension', 'palpitation', 'ecg'],
  Dermatology: ['derma', 'skin', 'rash', 'acne', 'hair', 'eczema', 'itch', 'allergy', 'pimple'],
  Orthopedics: ['ortho', 'bone', 'joint', 'knee', 'spine', 'back pain', 'fracture', 'muscle', 'sprain', 'shoulder', 'arthritis'],
  Pediatrics: ['pediatric', 'paediatric', 'child', 'baby', 'kid', 'infant', 'newborn', 'vaccination'],
  Neurology: ['neuro', 'brain', 'headache', 'migraine', 'nerve', 'seizure', 'dizziness', 'stroke', 'vertigo'],
  ENT: ['ent', 'ear', 'nose', 'throat', 'sinus', 'tonsil', 'hearing', 'snoring'],
  Gynecology: ['gyn', 'gynae', 'women', 'pregnancy', 'pcos', 'period', 'maternity', 'obstetric'],
  Psychiatry: ['psych', 'mental', 'anxiety', 'depression', 'stress', 'sleep', 'insomnia', 'panic'],
  Ophthalmology: ['ophthalm', 'eye', 'vision', 'blurry', 'cataract', 'glasses'],
  Gastroenterology: ['gastro', 'stomach', 'digest', 'acid', 'acidity', 'liver', 'ulcer', 'bowel'],
  Pulmonology: ['pulmo', 'lung', 'breath', 'asthma', 'bronchitis', 'shortness of breath'],
};

export function matchesSpecialtyOrIssue(
  specialtyName: string | undefined,
  query: string,
  description?: string
): boolean {
  const q = query.trim().toLowerCase();
  if (!q) return true;
  if (!specialtyName) return false;

  const specLower = specialtyName.toLowerCase();
  if (specLower.includes(q)) return true;
  if (description && description.toLowerCase().includes(q)) return true;

  for (const [spec, keywords] of Object.entries(SPECIALTY_KEYWORDS)) {
    if (specLower.includes(spec.toLowerCase()) || spec.toLowerCase().includes(specLower)) {
      if (keywords.some(kw => kw.includes(q) || q.includes(kw))) {
        return true;
      }
    }
  }
  return false;
}

export function getMatchingSpecialties(query: string): string[] {
  const q = query.trim();
  if (!q) return [];
  return Object.keys(SPECIALTY_KEYWORDS).filter(spec => matchesSpecialtyOrIssue(spec, q));
}
