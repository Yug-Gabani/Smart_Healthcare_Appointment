/**
 * Extract up to 2 uppercase initials from a doctor's display name,
 * ignoring leading honorifics ("Dr.") and trailing medical credentials (", MD").
 */
export function getDoctorInitials(name?: string | null): string {
  if (!name) return 'D';
  const withoutCreds = name.split(',')[0].trim();
  const withoutPrefix = withoutCreds.replace(/^dr\.?\s+/i, '').trim();
  if (!withoutPrefix) return 'D';
  const parts = withoutPrefix.split(/\s+/);
  if (parts.length === 1) {
    return parts[0].charAt(0).toUpperCase();
  }
  return (parts[0].charAt(0) + parts[parts.length - 1].charAt(0)).toUpperCase();
}
