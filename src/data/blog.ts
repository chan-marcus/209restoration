// Topics shown on the blog page, in sidebar order. Every post names one of
// these in its frontmatter: category: "Leaks and Flooding"
export const CATEGORIES = [
  'Leaks and Flooding',
  'Cleanup and Drying',
  'Mold',
  'Fire and Storm',
  'Costs and Hiring'
] as const;

// "Most Read" in the sidebar, by post slug. Ranked by Google clicks, then
// impressions, from Search Console for the three months to December 21, 2026.
// The site has no page-view analytics, so refresh this by hand now and then.
export const MOST_READ = [
  'emergency-water-extraction-what-to-expect',
  'water-in-crawl-space-after-rain',
  'sewage-backup-cleanup',
  'black-mold-removal-cost',
  'how-fast-mold-grows-after-water-damage'
];
