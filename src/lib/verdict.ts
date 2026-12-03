import type { CategorySlug } from './categories';

export type VerdictTier = 'verified' | 'caution' | 'quarantined';

export interface VerdictMeta {
  tier: VerdictTier;
  badgeLabel: string;
  badgeClass: string;
  scoreClass: string;
  monogramClass: string;
  isQuarantined: boolean;
}

/** Map numeric 0-100 verdict scores to consistent badge, pill, and security states. */
export function getVerdictMeta(score: number): VerdictMeta {
  if (score < 60) {
    return {
      tier: 'quarantined',
      badgeLabel: 'QUARANTINED · DO NOT RUN',
      badgeClass: 'badge-danger',
      scoreClass: 'score-pill--danger',
      monogramClass: 'monogram--danger',
      isQuarantined: true,
    };
  }
  if (score < 80) {
    return {
      tier: 'caution',
      badgeLabel: 'MIXED VERDICT',
      badgeClass: 'badge-warn',
      scoreClass: 'score-pill--warn',
      monogramClass: '',
      isQuarantined: false,
    };
  }
  return {
    tier: 'verified',
    badgeLabel: 'VERIFIED LIVE',
    badgeClass: 'badge-verified',
    scoreClass: '',
    monogramClass: '',
    isQuarantined: false,
  };
}

/** Minimal crisp 24x24 Lucide-style SVG path strings per category + quarantine alert. */
export function getCategoryIconSvg(category: CategorySlug, isQuarantined = false): string {
  if (isQuarantined) {
    return '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>';
  }
  switch (category) {
    case 'mcp-servers':
      return '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>';
    case 'cli-coding-agents':
      return '<polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/>';
    case 'ui-linters':
      return '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>';
    case 'local-llm-tools':
      return '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>';
    case 'dev-workflows':
      return '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="3" width="6" height="6" rx="1"/><rect x="9" y="15" width="6" height="6" rx="1"/><path d="M6 9v3a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1V9"/><path d="M12 13v2"/>';
  }
}
