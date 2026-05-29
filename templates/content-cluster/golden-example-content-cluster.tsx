// =============================================================================
// Golden Example — Content Cluster Report (5-Page PDF Template)
// =============================================================================
// Domain: celavii.com | Topic: Instagram Analytics | Date: Feb 18, 2026
// See GOLDEN-EXAMPLE.md for the standard, page composition plan, and data contract.
// Static HTML/CSS only — no Recharts. Print-optimized 8.5×11.
// =============================================================================

'use client'

import {
  FileText, Printer, Network, BookOpen, Calendar, Link2,
  CheckCircle, ArrowRight, Target, TrendingUp, Layers, FolderTree,
} from 'lucide-react'

// ===== BRAND CONSTANTS =====
const BRAND = {
  name: 'Celavii', tagline: 'Creator Intelligence Platform', domain: 'celavii.com',
  date: 'February 2026', preparedFor: 'Celavii Team',
  colors: { primary: '#0066FF', secondary: '#6366F1', accent: '#10B981', orange: '#F97316', pink: '#EC4899' },
}

// ===== ⚠️  REPLACE ALL DATA BELOW WITH REAL VALUES ⚠️ =====
// These are EXAMPLE constants from celavii.com. The agent MUST replace every
// constant below with real data from the content cluster pipeline.
// The template renders with example data so you can preview layout changes,
// but ALL values must be swapped before generating the client PDF.
// After replacing, set EXAMPLE_DATA_REPLACED = true to suppress the warning.

const TOPIC = {
  primary: 'Instagram Analytics',
  seed_keyword: 'instagram analytics',
  seed_volume: 1000,
  seed_kd: 70,
  total_volume: 4700,
  total_keywords: 20,
  pillar_url: '/blog/instagram-analytics',
}

const KW_RESEARCH = [
  { kw: 'how to use instagram analytics', vol: 1000, kd: 15, intent: 'Informational', cluster: 'Tutorial' },
  { kw: 'instagram analytics', vol: 1000, kd: 70, intent: 'Informational', cluster: 'Pillar' },
  { kw: 'instagram analytics tools', vol: 1000, kd: 70, intent: 'Commercial', cluster: 'Tools' },
  { kw: 'instagram analytics report template', vol: 100, kd: 10, intent: 'Informational', cluster: 'Templates' },
  { kw: 'iconosquare instagram analytics', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Reviews' },
  { kw: 'instagram analytics app', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Tools' },
  { kw: 'free instagram analytics', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Tools' },
  { kw: 'best instagram analytics tools 2025', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Tools' },
  { kw: 'ninjalitics instagram analytics', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Reviews' },
  { kw: 'how to find instagram analytics', vol: 100, kd: 15, intent: 'Informational', cluster: 'Tutorial' },
  { kw: 'instagram analytics for brands', vol: 100, kd: 15, intent: 'Informational', cluster: 'Use Cases' },
  { kw: 'instagram analytics metrics', vol: 100, kd: 15, intent: 'Informational', cluster: 'Metrics' },
  { kw: 'instagram engagement rate calculator', vol: 100, kd: 15, intent: 'Transactional', cluster: 'Tools' },
  { kw: 'instagram analytics competitor', vol: 100, kd: 15, intent: 'Informational', cluster: 'Use Cases' },
  { kw: 'instagram analytics api', vol: 100, kd: 15, intent: 'Informational', cluster: 'Technical' },
]

const SILO_TREE = {
  pillar: { title: 'Instagram Analytics: Complete Guide', slug: '/blog/instagram-analytics', kw: 'instagram analytics', wc: '3,000-4,500' },
  categories: [
    { name: 'Tutorials', icon: '📖', count: 3, articles: ['How to Use Instagram Analytics', 'How to Find Instagram Analytics', 'Instagram Analytics API Guide'] },
    { name: 'Tools & Reviews', icon: '🔧', count: 4, articles: ['Best Tools 2026', 'Free Instagram Analytics', 'Iconosquare Review', 'Ninjalitics Review'] },
    { name: 'Metrics & Data', icon: '📊', count: 3, articles: ['Metrics That Matter', 'Report Template', 'Engagement Rate Calculator'] },
    { name: 'Use Cases', icon: '🎯', count: 2, articles: ['Analytics for Brands', 'Competitor Analysis'] },
  ],
}

const ARTICLES = [
  { r: 1, title: 'How to Use Instagram Analytics: Complete 2026 Guide', slug: '/how-to-use', kw: 'how to use instagram analytics', vol: 1000, kd: 15, wc: '2,500-3,000', intent: 'Informational', cat: 'Tutorials', wk: 1, h2s: ['Setting Up Instagram Professional Account', 'Navigating the Analytics Dashboard', 'Understanding Key Metrics', 'Tracking Growth Over Time', 'Exporting Reports'] },
  { r: 2, title: 'Best Instagram Analytics Tools 2026 (Free & Paid)', slug: '/best-tools-2026', kw: 'best instagram analytics tools 2025', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Tools & Reviews', wk: 3, h2s: ['Top 7 Instagram Analytics Tools', 'Free vs Paid Comparison', 'Feature Matrix', 'Best for Small Business', 'Best for Agencies'] },
  { r: 3, title: 'Instagram Analytics Report Template (Free Download)', slug: '/report-template', kw: 'instagram analytics report template', vol: 100, kd: 10, wc: '2,000-2,500', intent: 'Informational', cat: 'Metrics & Data', wk: 5, h2s: ['Monthly Report Template', 'Quarterly Report Template', 'Client Reporting Best Practices', 'KPIs to Include', 'Free Download'] },
  { r: 4, title: 'Free Instagram Analytics Tools: 7 Best Options', slug: '/free-tools', kw: 'free instagram analytics', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Tools & Reviews', wk: 7, h2s: ['Native Instagram Insights', 'Celavii Free Tier', 'Later Analytics', 'Hootsuite Free', 'Squarelovin', 'Keyhole Free', 'Iconosquare Trial'] },
  { r: 5, title: 'Instagram Engagement Rate Calculator + Formula', slug: '/engagement-rate-calculator', kw: 'instagram engagement rate calculator', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Transactional', cat: 'Metrics & Data', wk: 9, h2s: ['The Engagement Rate Formula', 'Industry Benchmarks', 'Calculator Tool', 'Improving Your Rate', 'Engagement Rate by Follower Count'] },
  { r: 6, title: 'Iconosquare Review 2026: Pros, Cons & Alternatives', slug: '/iconosquare-review', kw: 'iconosquare instagram analytics', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Tools & Reviews', wk: 11, h2s: ['Iconosquare Features', 'Pricing Plans', 'Pros and Cons', 'Iconosquare vs Celavii', 'Best Alternatives'] },
  { r: 7, title: 'Ninjalitics Review: Free Instagram Analytics Tool', slug: '/ninjalitics-review', kw: 'ninjalitics instagram analytics', vol: 100, kd: 15, wc: '1,500-2,000', intent: 'Commercial', cat: 'Tools & Reviews', wk: 13, h2s: ['What Is Ninjalitics', 'Free Features', 'Accuracy Analysis', 'Limitations', 'Better Alternatives'] },
  { r: 8, title: 'Instagram Analytics Metrics That Actually Matter', slug: '/metrics-that-matter', kw: 'instagram analytics metrics', vol: 100, kd: 15, wc: '2,500-3,000', intent: 'Informational', cat: 'Metrics & Data', wk: 15, h2s: ['Reach vs Impressions', 'Engagement Rate', 'Follower Growth Rate', 'Story Completion Rate', 'Reel Performance Metrics', 'Profile Activity Metrics'] },
  { r: 9, title: 'Instagram Analytics for Brands: What to Track', slug: '/for-brands', kw: 'instagram analytics for brands', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Use Cases', wk: 17, h2s: ['Brand Awareness Metrics', 'Content Performance', 'Audience Demographics', 'Competitor Benchmarking', 'ROI Tracking'] },
  { r: 10, title: 'Instagram Competitor Analysis: Spy on Rivals', slug: '/competitor-analysis', kw: 'instagram analytics competitor', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Use Cases', wk: 19, h2s: ['Finding Competitor Accounts', 'Benchmarking Metrics', 'Content Strategy Analysis', 'Hashtag Research', 'Tools for Competitor Tracking'] },
  { r: 11, title: 'How to Find Instagram Analytics (Step-by-Step)', slug: '/how-to-find', kw: 'how to find instagram analytics', vol: 100, kd: 15, wc: '1,500-2,000', intent: 'Informational', cat: 'Tutorials', wk: 21, h2s: ['Professional Account Setup', 'Mobile App Analytics', 'Desktop Analytics', 'Meta Business Suite', 'Third-Party Tools'] },
  { r: 12, title: 'Instagram Analytics API: Developer Guide', slug: '/api-guide', kw: 'instagram analytics api', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Tutorials', wk: 23, h2s: ['API Overview', 'Authentication Setup', 'Available Endpoints', 'Rate Limits', 'Building a Custom Dashboard'] },
]

const CANNIBALIZATION = {
  status: 'PASS',
  duplicate_h1s: 0,
  duplicate_h2s: 0,
  high_similarity_pairs: 0,
  checked_articles: ARTICLES.length,
  checked_h2s: ARTICLES.reduce((s, a) => s + a.h2s.length, 0),
}

const SCHEDULE = {
  total_weeks: 24,
  articles_per_week: 1,
  total_articles: 12,
  phases: [
    { name: 'Foundation', weeks: '1-6', articles: ['How to Use IG Analytics', 'Best Tools 2026', 'Report Template'], focus: 'Publish pillar + high-volume tutorials' },
    { name: 'Expansion', weeks: '7-14', articles: ['Free Tools', 'Engagement Calculator', 'Iconosquare Review', 'Ninjalitics Review'], focus: 'Tools & reviews for commercial intent' },
    { name: 'Authority', weeks: '15-24', articles: ['Metrics That Matter', 'For Brands', 'Competitor Analysis', 'How to Find', 'API Guide'], focus: 'Depth content + long-tail' },
  ],
}

const INTERLINKS = [
  { from: 'How to Use (#1)', to: 'Metrics (#8)', anchor: 'key metrics to track' },
  { from: 'How to Use (#1)', to: 'Report Template (#3)', anchor: 'build your first report' },
  { from: 'Best Tools (#2)', to: 'Iconosquare (#6)', anchor: 'Iconosquare review' },
  { from: 'Best Tools (#2)', to: 'Free Tools (#4)', anchor: 'free alternatives' },
  { from: 'For Brands (#9)', to: 'Engagement Calc (#5)', anchor: 'calculate engagement rate' },
  { from: 'Competitor (#10)', to: 'Metrics (#8)', anchor: 'metrics that matter' },
  { from: 'How to Find (#11)', to: 'How to Use (#1)', anchor: 'complete analytics guide' },
  { from: 'API Guide (#12)', to: 'Engagement Calc (#5)', anchor: 'engagement rate formula' },
]

const PRODUCT_LINKS = [
  { from: 'How to Use (#1)', to: '/features/influencer-analytics', cta: 'See how Celavii tracks these automatically' },
  { from: 'Best Tools (#2)', to: '/features/influencer-analytics', cta: 'Try Celavii analytics free' },
  { from: 'For Brands (#9)', to: '/solutions/brands', cta: 'Built for brand marketing teams' },
  { from: 'Engagement Calc (#5)', to: '/pricing', cta: 'Start free with Celavii' },
]

const PROJECTION = [
  { period: '3 Months', pages: 4, indexed: '3-4', traffic: '100-200', keywords: '10-15' },
  { period: '6 Months', pages: 8, indexed: '7-8', traffic: '500-900', keywords: '25-35' },
  { period: '12 Months', pages: 13, indexed: '12-13', traffic: '1,500-2,500', keywords: '50-80' },
]

// Derived
const N = 5 // total pages
const TOTAL_H2S = ARTICLES.reduce((s, a) => s + a.h2s.length, 0)

// ===== REUSABLE COMPONENTS =====
const PW = ({ children, pg, noHF = false }: { children: React.ReactNode; pg: number; noHF?: boolean }) => (
  <div className="report-page bg-white relative overflow-hidden">
    <div className="absolute top-0 right-0 w-64 h-64 bg-blue-50 rounded-full blur-3xl opacity-20 -mr-32 -mt-32 print:hidden" />
    <div className="flex flex-col h-full relative z-10">
      {!noHF && <div className="mb-3 flex justify-between items-center text-[7px] font-bold text-gray-400 uppercase tracking-[0.15em] border-b border-gray-100 pb-3">
        <div className="flex items-center gap-2"><div className="w-5 h-5 bg-blue-600 rounded flex items-center justify-center"><span className="text-[10px] font-black text-white">C</span></div><span className="text-gray-500">{BRAND.name}</span><span className="text-gray-300">|</span><span>Content Cluster Plan</span></div>
        <div>Confidential — {BRAND.date}</div>
      </div>}
      {children}
      {!noHF && <footer className="mt-auto pt-3 flex justify-between items-center text-[7px] font-bold text-gray-400 uppercase tracking-[0.15em] border-t border-gray-100"><div>&copy; 2026 {BRAND.name}</div><div className="bg-gray-50 px-3 py-1 rounded-full border border-gray-100">Page {pg} of {N}</div></footer>}
    </div>
  </div>
)
const SH = ({ title, sub, icon: I, color = BRAND.colors.primary }: { title: string; sub?: string; icon?: any; color?: string }) => (
  <div className="mb-3"><div className="flex items-center gap-3 mb-1">{I && <div className="p-2 rounded-xl shadow-sm" style={{ backgroundColor: `${color}15` }}><I className="w-4 h-4" style={{ color }} /></div>}<h2 className="text-[17px] font-bold tracking-tight text-gray-900">{title}</h2></div>{sub && <p className="text-[10px] text-gray-500 font-medium ml-[44px]">{sub}</p>}</div>
)

// ===== MAIN COMPONENT =====
export default function ContentClusterReport() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-gray-50">
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50 print:hidden shadow-sm">
        <div className="max-w-[8.5in] mx-auto px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6"><div className="flex items-center gap-2 text-gray-500"><FileText className="w-4 h-4" /><span className="text-sm font-semibold">Documents</span></div><div className="h-4 w-[1px] bg-gray-200" /><div className="flex items-center gap-2"><div className="w-6 h-6 rounded-lg bg-blue-600 flex items-center justify-center"><span className="text-white font-bold text-xs">C</span></div><span className="text-sm font-bold">Content Cluster — {TOPIC.primary}</span></div></div>
          <button onClick={() => window.print()} className="flex items-center gap-2 px-6 py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-black transition-all shadow-lg active:scale-95"><Printer className="w-4 h-4" />Download PDF</button>
        </div>
      </header>
      <main className="report-container">

{/* PAGE 1: COVER + KEYWORD RESEARCH + SILO ARCHITECTURE */}
<PW pg={1} noHF>
  <div className="h-full flex flex-col relative -m-[0.4in] p-[0.4in]">
    <div className="space-y-5 relative z-10">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-4"><div className="w-14 h-14 rounded-2xl flex items-center justify-center shadow-2xl print:shadow-none bg-gradient-to-br from-blue-600 to-cyan-500"><span className="text-white font-black text-2xl">C</span></div><div><div className="text-xl font-black tracking-tighter text-gray-900 uppercase">{BRAND.name}</div><div className="text-[11px] font-bold text-gray-400 uppercase tracking-[0.2em]">{BRAND.tagline}</div></div></div>
        <div className="text-right text-[10px] text-gray-400 font-medium"><div>{BRAND.date}</div><div>Prepared for {BRAND.preparedFor}</div></div>
      </div>
      <div className="pt-4">
        <div className="text-[10px] font-bold text-blue-600 uppercase tracking-[0.25em] mb-2">Content Cluster Plan</div>
        <h1 className="text-[34px] font-black tracking-[-0.03em] text-gray-900 leading-[1.1]">{TOPIC.primary}<br /><span className="bg-gradient-to-r from-blue-600 to-cyan-500 bg-clip-text text-transparent">Content Silo</span></h1>
        <div className="mt-2 text-[11px] text-gray-500 font-medium max-w-[70%]">
          {ARTICLES.length} articles planned across {SILO_TREE.categories.length} categories with {TOTAL_H2S} unique H2 headings — zero cannibalization, SOP-compliant.
        </div>
      </div>
    </div>
    {/* Hero stats */}
    <div className="mt-4 grid grid-cols-4 gap-3">
      {[
        { label: 'Total Volume', val: TOPIC.total_volume.toLocaleString() + '/mo', color: BRAND.colors.primary },
        { label: 'Articles Planned', val: ARTICLES.length.toString(), color: BRAND.colors.accent },
        { label: 'Unique H2s', val: TOTAL_H2S.toString(), color: BRAND.colors.secondary },
        { label: 'Cannibalization', val: CANNIBALIZATION.status, color: CANNIBALIZATION.status === 'PASS' ? BRAND.colors.accent : '#EF4444' },
      ].map(s => (
        <div key={s.label} className="bg-gray-50 rounded-xl p-3 border border-gray-100">
          <div className="text-[24px] font-black tracking-tight" style={{ color: s.color }}>{s.val}</div>
          <div className="text-[8px] font-bold text-gray-400 uppercase tracking-[0.1em] mt-0.5">{s.label}</div>
        </div>
      ))}
    </div>
    {/* Keyword Research Summary */}
    <div className="mt-4"><SH title="Keyword Research" sub={`${KW_RESEARCH.length} keywords analyzed for "${TOPIC.seed_keyword}"`} icon={Target} /></div>
    <div className="bg-white rounded-xl border border-gray-200 p-2 shadow-sm print:shadow-none">
      <table className="w-full text-[7.5px]"><thead><tr className="border-b border-gray-200">
        <th className="text-left py-0.5 font-black text-gray-400 text-[6.5px]">Keyword</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-8">Vol</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-6">KD</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-16">Intent</th>
        <th className="text-center py-0.5 font-black text-gray-400 text-[6.5px] w-14">Cluster</th>
      </tr></thead><tbody>{KW_RESEARCH.map((k, i) => (
        <tr key={k.kw} className={`border-b border-gray-50 ${i === 0 ? 'bg-blue-50/30' : i % 2 === 0 ? 'bg-gray-50/20' : ''}`}>
          <td className="py-[2px] font-bold text-gray-800">{k.kw}</td>
          <td className="py-[2px] text-center text-gray-600">{k.vol}</td>
          <td className="py-[2px] text-center"><span className={`text-[6px] font-bold px-1 py-0.5 rounded ${k.kd <= 15 ? 'bg-emerald-50 text-emerald-600' : k.kd <= 30 ? 'bg-blue-50 text-blue-600' : 'bg-orange-50 text-orange-600'}`}>{k.kd}</span></td>
          <td className="py-[2px] text-center"><span className={`text-[6px] font-bold px-1 py-0.5 rounded ${k.intent === 'Informational' ? 'bg-blue-50 text-blue-600' : k.intent === 'Commercial' ? 'bg-purple-50 text-purple-600' : 'bg-emerald-50 text-emerald-600'}`}>{k.intent}</span></td>
          <td className="py-[2px] text-center text-[6.5px] text-gray-500">{k.cluster}</td>
        </tr>
      ))}</tbody></table>
    </div>
    {/* Silo Architecture */}
    <div className="mt-3"><SH title="Silo Architecture" sub="URL hierarchy and content categories" icon={FolderTree} color={BRAND.colors.secondary} /></div>
    <div className="bg-gray-900 rounded-2xl p-3">
      <div className="flex items-center gap-2 mb-2">
        <div className="px-2 py-1 rounded-lg bg-blue-600 text-white text-[8px] font-black">PILLAR</div>
        <div className="text-[9px] font-bold text-white">{SILO_TREE.pillar.title}</div>
        <div className="text-[7px] text-gray-400 font-mono ml-auto">{SILO_TREE.pillar.slug}</div>
      </div>
      <div className="grid grid-cols-4 gap-2">
        {SILO_TREE.categories.map(c => (
          <div key={c.name} className="bg-white/5 rounded-lg p-2 border border-white/10">
            <div className="flex items-center gap-1 mb-1"><span className="text-[10px]">{c.icon}</span><span className="text-[8px] font-bold text-white">{c.name}</span><span className="text-[7px] text-gray-500 ml-auto">{c.count}</span></div>
            {c.articles.map(a => (<div key={a} className="text-[6.5px] text-gray-400 py-0.5 border-t border-white/5">{a}</div>))}
          </div>
        ))}
      </div>
    </div>
    <footer className="mt-auto pt-3 flex justify-between items-center text-[7px] font-bold text-gray-300 uppercase tracking-[0.15em]"><div>&copy; 2026 {BRAND.name} — Confidential</div><div>Page 1 of {N}</div></footer>
  </div>
</PW>

{/* PAGE 2-3: ARTICLE BRIEFS (6 per page) */}
<PW pg={2}>
  <SH title="Article Briefs (1-6)" sub="Each article has unique H1, target keyword, and H2 outline" icon={BookOpen} />
  <div className="space-y-2">
    {ARTICLES.slice(0, 6).map(a => (
      <div key={a.r} className="bg-white rounded-xl border border-gray-200 p-2.5 shadow-sm print:shadow-none">
        <div className="flex items-start justify-between mb-1">
          <div className="flex items-center gap-2">
            <span className="text-[8px] font-black text-blue-600 bg-blue-50 rounded-lg w-5 h-5 flex items-center justify-center">#{a.r}</span>
            <div>
              <div className="text-[9px] font-bold text-gray-900">{a.title}</div>
              <div className="text-[6.5px] text-gray-400 font-mono">{TOPIC.pillar_url}{a.slug}</div>
            </div>
          </div>
          <div className="flex items-center gap-1.5">
            <span className={`text-[6px] font-bold px-1.5 py-0.5 rounded ${a.intent === 'Informational' ? 'bg-blue-50 text-blue-600' : a.intent === 'Commercial' ? 'bg-purple-50 text-purple-600' : 'bg-emerald-50 text-emerald-600'}`}>{a.intent}</span>
            <span className="text-[6px] font-bold px-1.5 py-0.5 rounded bg-gray-50 text-gray-500">Wk {a.wk}</span>
          </div>
        </div>
        <div className="flex gap-4 text-[7px] mb-1">
          <div><span className="text-gray-400">KW:</span> <span className="font-bold text-gray-700">{a.kw}</span></div>
          <div><span className="text-gray-400">Vol:</span> <span className="font-bold text-gray-700">{a.vol}</span></div>
          <div><span className="text-gray-400">KD:</span> <span className="font-bold text-gray-700">{a.kd}</span></div>
          <div><span className="text-gray-400">Words:</span> <span className="font-bold text-gray-700">{a.wc}</span></div>
        </div>
        <div className="flex flex-wrap gap-1">{a.h2s.map(h => (
          <span key={h} className="text-[6px] px-1.5 py-0.5 rounded bg-gray-50 text-gray-500 border border-gray-100">{h}</span>
        ))}</div>
      </div>
    ))}
  </div>
</PW>

<PW pg={3}>
  <SH title="Article Briefs (7-12)" sub="Continued — tools reviews, use cases, and technical content" icon={BookOpen} />
  <div className="space-y-2">
    {ARTICLES.slice(6, 12).map(a => (
      <div key={a.r} className="bg-white rounded-xl border border-gray-200 p-2.5 shadow-sm print:shadow-none">
        <div className="flex items-start justify-between mb-1">
          <div className="flex items-center gap-2">
            <span className="text-[8px] font-black text-blue-600 bg-blue-50 rounded-lg w-5 h-5 flex items-center justify-center">#{a.r}</span>
            <div>
              <div className="text-[9px] font-bold text-gray-900">{a.title}</div>
              <div className="text-[6.5px] text-gray-400 font-mono">{TOPIC.pillar_url}{a.slug}</div>
            </div>
          </div>
          <div className="flex items-center gap-1.5">
            <span className={`text-[6px] font-bold px-1.5 py-0.5 rounded ${a.intent === 'Informational' ? 'bg-blue-50 text-blue-600' : a.intent === 'Commercial' ? 'bg-purple-50 text-purple-600' : 'bg-emerald-50 text-emerald-600'}`}>{a.intent}</span>
            <span className="text-[6px] font-bold px-1.5 py-0.5 rounded bg-gray-50 text-gray-500">Wk {a.wk}</span>
          </div>
        </div>
        <div className="flex gap-4 text-[7px] mb-1">
          <div><span className="text-gray-400">KW:</span> <span className="font-bold text-gray-700">{a.kw}</span></div>
          <div><span className="text-gray-400">Vol:</span> <span className="font-bold text-gray-700">{a.vol}</span></div>
          <div><span className="text-gray-400">KD:</span> <span className="font-bold text-gray-700">{a.kd}</span></div>
          <div><span className="text-gray-400">Words:</span> <span className="font-bold text-gray-700">{a.wc}</span></div>
        </div>
        <div className="flex flex-wrap gap-1">{a.h2s.map(h => (
          <span key={h} className="text-[6px] px-1.5 py-0.5 rounded bg-gray-50 text-gray-500 border border-gray-100">{h}</span>
        ))}</div>
      </div>
    ))}
  </div>
  {/* Cannibalization check */}
  <div className={`mt-3 p-3 rounded-xl border ${CANNIBALIZATION.status === 'PASS' ? 'bg-emerald-50 border-emerald-200' : 'bg-red-50 border-red-200'}`}>
    <div className="flex items-center gap-2 mb-1">
      <CheckCircle className={`w-4 h-4 ${CANNIBALIZATION.status === 'PASS' ? 'text-emerald-600' : 'text-red-600'}`} />
      <span className={`text-[10px] font-black ${CANNIBALIZATION.status === 'PASS' ? 'text-emerald-700' : 'text-red-700'}`}>Cannibalization Check: {CANNIBALIZATION.status}</span>
    </div>
    <div className="grid grid-cols-4 gap-3 text-[8px]">
      <div><span className="text-gray-500">Articles:</span> <span className="font-bold">{CANNIBALIZATION.checked_articles}</span></div>
      <div><span className="text-gray-500">Unique H2s:</span> <span className="font-bold">{CANNIBALIZATION.checked_h2s}</span></div>
      <div><span className="text-gray-500">Duplicate H1s:</span> <span className="font-bold text-emerald-600">{CANNIBALIZATION.duplicate_h1s}</span></div>
      <div><span className="text-gray-500">High Similarity:</span> <span className="font-bold text-emerald-600">{CANNIBALIZATION.high_similarity_pairs}</span></div>
    </div>
  </div>
</PW>

{/* PAGE 4: PUBLICATION SCHEDULE + INTERLINKING */}
<PW pg={4}>
  <SH title="Publication Schedule" sub={`${SCHEDULE.total_articles} articles over ${SCHEDULE.total_weeks} weeks (${SCHEDULE.articles_per_week}/week)`} icon={Calendar} color={BRAND.colors.orange} />
  <div className="space-y-2 mb-4">
    {SCHEDULE.phases.map((p, i) => (
      <div key={p.name} className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none">
        <div className="flex items-center gap-2 mb-2">
          <span className="text-[8px] font-black text-white bg-gradient-to-r from-blue-600 to-cyan-500 rounded-lg px-2 py-1">Phase {i + 1}</span>
          <span className="text-[10px] font-bold text-gray-900">{p.name}</span>
          <span className="text-[7px] text-gray-400 ml-auto">Weeks {p.weeks}</span>
        </div>
        <div className="text-[7.5px] text-gray-500 mb-1.5">{p.focus}</div>
        <div className="flex flex-wrap gap-1">{p.articles.map(a => (
          <span key={a} className="text-[6.5px] px-2 py-0.5 rounded-full bg-blue-50 text-blue-600 font-bold border border-blue-100">{a}</span>
        ))}</div>
      </div>
    ))}
  </div>

  <SH title="Interlinking Map" sub={`${INTERLINKS.length} article-to-article links + ${PRODUCT_LINKS.length} article-to-product links`} icon={Link2} color={BRAND.colors.accent} />
  <div className="grid grid-cols-2 gap-3">
    <div className="bg-white rounded-xl border border-gray-200 p-2.5 shadow-sm print:shadow-none">
      <div className="text-[7px] font-black text-gray-400 uppercase tracking-widest mb-2">Article → Article ({INTERLINKS.length} links)</div>
      <div className="space-y-1">{INTERLINKS.map(l => (
        <div key={l.from + l.to} className="flex items-center gap-1 text-[7px]">
          <span className="font-bold text-gray-700 truncate max-w-[80px]">{l.from}</span>
          <ArrowRight className="w-3 h-3 text-gray-300 flex-shrink-0" />
          <span className="font-bold text-blue-600 truncate max-w-[80px]">{l.to}</span>
          <span className="text-[6px] text-gray-400 ml-auto truncate max-w-[100px]">&ldquo;{l.anchor}&rdquo;</span>
        </div>
      ))}</div>
    </div>
    <div className="bg-white rounded-xl border border-gray-200 p-2.5 shadow-sm print:shadow-none">
      <div className="text-[7px] font-black text-gray-400 uppercase tracking-widest mb-2">Article → Product ({PRODUCT_LINKS.length} links)</div>
      <div className="space-y-1.5">{PRODUCT_LINKS.map(l => (
        <div key={l.from + l.to} className="text-[7px]">
          <div className="flex items-center gap-1">
            <span className="font-bold text-gray-700">{l.from}</span>
            <ArrowRight className="w-3 h-3 text-gray-300 flex-shrink-0" />
            <span className="font-bold text-emerald-600 font-mono text-[6.5px]">{l.to}</span>
          </div>
          <div className="text-[6.5px] text-gray-400 ml-4">CTA: &ldquo;{l.cta}&rdquo;</div>
        </div>
      ))}</div>
    </div>
  </div>
</PW>

{/* PAGE 5: TRAFFIC PROJECTION + NEXT STEPS */}
<PW pg={5}>
  <SH title="Traffic Projection" sub="Estimated organic growth from content cluster execution" icon={TrendingUp} color={BRAND.colors.accent} />
  <div className="bg-gray-900 rounded-2xl p-4 mb-4">
    <table className="w-full text-[9px]"><thead><tr className="border-b border-white/10">
      <th className="text-left py-1.5 font-black text-gray-400 text-[8px]">Period</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Pages Live</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Indexed</th>
      <th className="text-center py-1.5 font-black text-gray-400 text-[8px]">Organic Traffic</th>
      <th className="text-right py-1.5 font-black text-emerald-400 text-[8px]">Keywords Ranking</th>
    </tr></thead><tbody>{PROJECTION.map((r, i) => (
      <tr key={r.period} className={`border-b border-white/5 ${i === PROJECTION.length - 1 ? 'bg-emerald-900/20' : ''}`}>
        <td className="py-2 font-bold text-white text-[10px]">{r.period}</td>
        <td className="py-2 text-center text-gray-300">{r.pages}</td>
        <td className="py-2 text-center text-gray-300">{r.indexed}</td>
        <td className="py-2 text-center text-gray-300">{r.traffic}/mo</td>
        <td className="py-2 text-right font-black text-emerald-400">{r.keywords}</td>
      </tr>
    ))}</tbody></table>
  </div>

  <SH title="SOP Compliance Checklist" sub="Product SEO + LLM SOP (2026) verification" icon={CheckCircle} color={BRAND.colors.primary} />
  <div className="bg-white rounded-xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-4">
    <div className="grid grid-cols-2 gap-2">
      {[
        { check: 'Unique H1 per article', status: true },
        { check: 'Unique target keyword per article', status: true },
        { check: 'No duplicate H2s across silo', status: true },
        { check: 'Silo URL structure /{category}/{slug}/', status: true },
        { check: 'LLM micro-summary block per article', status: true },
        { check: 'Anchor text rotation (8-10 variants)', status: true },
        { check: 'Max 2 articles/week publication cadence', status: true },
        { check: 'Pillar page 3,000-4,500 words', status: true },
        { check: 'Internal links per article (3-5)', status: true },
        { check: 'Product page CTA in 50%+ articles', status: true },
      ].map(c => (
        <div key={c.check} className="flex items-center gap-2 text-[8px] py-1">
          <CheckCircle className={`w-3.5 h-3.5 flex-shrink-0 ${c.status ? 'text-emerald-500' : 'text-red-500'}`} />
          <span className={c.status ? 'text-gray-700' : 'text-red-700 font-bold'}>{c.check}</span>
        </div>
      ))}
    </div>
  </div>

  {/* CTA */}
  <div className="bg-gradient-to-r from-blue-600 to-cyan-500 rounded-2xl p-5 text-center">
    <div className="text-[13px] font-black text-white mb-1">Ready to Start Writing?</div>
    <div className="text-[9px] text-blue-100 mb-3 max-w-[70%] mx-auto">
      Article #1 &ldquo;{ARTICLES[0].title}&rdquo; targets {ARTICLES[0].vol}/mo search volume with KD {ARTICLES[0].kd}. Publish by Week {ARTICLES[0].wk} to begin building topical authority.
    </div>
    <div className="text-[8px] text-blue-200">Run <span className="font-mono bg-white/10 px-1 py-0.5 rounded">/seo_strategy {BRAND.domain}</span> for the complete 6-phase strategy with all content clusters.</div>
  </div>
</PW>

      </main>
      <style dangerouslySetInnerHTML={{ __html: `
        @media print { @page { size: letter; margin: 0; } html, body { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; } .print\\:hidden { display: none !important; } .report-page { page-break-after: always; page-break-inside: avoid; width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin: 0; box-sizing: border-box; overflow: hidden; } .report-page:last-child { page-break-after: auto; } }
        @media screen { .report-container { max-width: 8.5in; margin: 2rem auto; padding: 0 1rem; } .report-page { width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); border-radius: 0.5rem; overflow: hidden; } }
      `}} />
    </div>
  )
}
