// =============================================================================
// Golden Example — Content Cluster Report (5-Page PDF Template)
// =============================================================================
// Domain: acme.com | Topic: Modular Workbench Guides | Date: Feb 18, 2026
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
  name: 'Acme', tagline: 'Modular Workshop Tools', domain: 'acme.com',
  date: 'February 2026', preparedFor: 'Acme Team',
  colors: { primary: '#0066FF', secondary: '#6366F1', accent: '#10B981', orange: '#F97316', pink: '#EC4899' },
}

// ===== ⚠️  REPLACE ALL DATA BELOW WITH REAL VALUES ⚠️ =====
// These are EXAMPLE constants from the fictional acme.com reference project.
// The agent MUST replace every constant below with real data from the content
// cluster pipeline. The template renders with example data so you can preview
// layout changes, but ALL values must be swapped before generating the client PDF.
// After replacing, set EXAMPLE_DATA_REPLACED = true to suppress the warning.

const TOPIC = {
  primary: 'Modular Workbench Guides',
  seed_keyword: 'modular workbench',
  seed_volume: 1000,
  seed_kd: 70,
  total_volume: 4700,
  total_keywords: 20,
  pillar_url: '/blog/modular-workbench-guides',
}

const KW_RESEARCH = [
  { kw: 'how to build a modular workbench', vol: 1000, kd: 15, intent: 'Informational', cluster: 'Tutorial' },
  { kw: 'modular workbench', vol: 1000, kd: 70, intent: 'Informational', cluster: 'Pillar' },
  { kw: 'modular workbench plans', vol: 1000, kd: 70, intent: 'Commercial', cluster: 'Plans' },
  { kw: 'workbench plans pdf', vol: 100, kd: 10, intent: 'Informational', cluster: 'Templates' },
  { kw: 'rockler modular workbench', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Reviews' },
  { kw: 'workbench planner app', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Tools' },
  { kw: 'free workbench plans', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Plans' },
  { kw: 'best workbenches 2026', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Reviews' },
  { kw: 'kreg modular workbench', vol: 100, kd: 15, intent: 'Commercial', cluster: 'Reviews' },
  { kw: 'how to set up a workshop', vol: 100, kd: 15, intent: 'Informational', cluster: 'Tutorial' },
  { kw: 'workbench for pro shops', vol: 100, kd: 15, intent: 'Informational', cluster: 'Use Cases' },
  { kw: 'workbench dimensions', vol: 100, kd: 15, intent: 'Informational', cluster: 'Metrics' },
  { kw: 'workbench weight calculator', vol: 100, kd: 15, intent: 'Transactional', cluster: 'Tools' },
  { kw: 'modular workbench vs fixed', vol: 100, kd: 15, intent: 'Informational', cluster: 'Use Cases' },
  { kw: 'workbench accessories api', vol: 100, kd: 15, intent: 'Informational', cluster: 'Technical' },
]

const SILO_TREE = {
  pillar: { title: 'Modular Workbench Guides: Complete Guide', slug: '/blog/modular-workbench-guides', kw: 'modular workbench', wc: '3,000-4,500' },
  categories: [
    { name: 'Tutorials', icon: '📖', count: 3, articles: ['How to Build a Modular Workbench', 'How to Set Up a Workshop', 'Workbench Accessories API Guide'] },
    { name: 'Plans & Reviews', icon: '🔧', count: 4, articles: ['Best Workbenches 2026', 'Free Workbench Plans', 'Kreg Review', 'Rockler Review'] },
    { name: 'Metrics & Data', icon: '📊', count: 3, articles: ['Dimensions That Matter', 'Workbench Plans PDF', 'Weight Calculator'] },
    { name: 'Use Cases', icon: '🎯', count: 2, articles: ['Workbench for Pro Shops', 'Modular vs Fixed'] },
  ],
}

const ARTICLES = [
  { r: 1, title: 'How to Build a Modular Workbench: Complete 2026 Guide', slug: '/how-to-build', kw: 'how to build a modular workbench', vol: 1000, kd: 15, wc: '2,500-3,000', intent: 'Informational', cat: 'Tutorials', wk: 1, h2s: ['Choosing a Workbench Footprint', 'Frame Construction Basics', 'Top Surface Options', 'Fixturing and Accessory Mounts', 'Finishing and Maintenance'] },
  { r: 2, title: 'Best Workbenches 2026 (Free & Paid Plans)', slug: '/best-workbenches-2026', kw: 'best workbenches 2026', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Plans & Reviews', wk: 3, h2s: ['Top 7 Modular Workbenches', 'Free vs Paid Plan Comparison', 'Feature Matrix', 'Best for Hobbyists', 'Best for Pro Shops'] },
  { r: 3, title: 'Workbench Plans PDF (Free Download)', slug: '/workbench-plans-pdf', kw: 'workbench plans pdf', vol: 100, kd: 10, wc: '2,000-2,500', intent: 'Informational', cat: 'Metrics & Data', wk: 5, h2s: ['Bench-Only Plan Sheet', 'Full-Shop Layout Plan', 'Shop Build Best Practices', 'Dimensions to Include', 'Free Download'] },
  { r: 4, title: 'Free Workbench Plans: 7 Best Options', slug: '/free-plans', kw: 'free workbench plans', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Plans & Reviews', wk: 7, h2s: ['Native Maker Mag Plans', 'Acme Starter Plan', 'Lee Valley Free Plans', 'Garage Journal Open Plans', 'Fine Woodworking Sketches', 'Rockler Starter Plan', 'Kreg Plan Library'] },
  { r: 5, title: 'Workbench Weight Calculator + Formula', slug: '/weight-calculator', kw: 'workbench weight calculator', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Transactional', cat: 'Metrics & Data', wk: 9, h2s: ['The Load Formula', 'Capacity Benchmarks', 'Calculator Tool', 'Improving Stiffness', 'Capacity by Top Material'] },
  { r: 6, title: 'Rockler Modular Workbench Review 2026: Pros, Cons & Alternatives', slug: '/rockler-review', kw: 'rockler modular workbench', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Commercial', cat: 'Plans & Reviews', wk: 11, h2s: ['Rockler Features', 'Pricing Plans', 'Pros and Cons', 'Rockler vs Acme', 'Best Alternatives'] },
  { r: 7, title: 'Kreg Modular Workbench Review: Hobbyist-Grade Build', slug: '/kreg-review', kw: 'kreg modular workbench', vol: 100, kd: 15, wc: '1,500-2,000', intent: 'Commercial', cat: 'Plans & Reviews', wk: 13, h2s: ['What Is the Kreg System', 'Stock Features', 'Build Accuracy', 'Limitations', 'Better Alternatives'] },
  { r: 8, title: 'Workbench Dimensions That Actually Matter', slug: '/dimensions-that-matter', kw: 'workbench dimensions', vol: 100, kd: 15, wc: '2,500-3,000', intent: 'Informational', cat: 'Metrics & Data', wk: 15, h2s: ['Working Height vs Knuckle Height', 'Bench Depth Tradeoffs', 'Top Thickness for Vibration', 'Stretcher Geometry', 'Accessory Rail Heights', 'Caster Clearance'] },
  { r: 9, title: 'Workbench for Pro Shops: What to Spec', slug: '/for-pro-shops', kw: 'workbench for pro shops', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Use Cases', wk: 17, h2s: ['Production-Floor Layout', 'Top Material Selection', 'Vise Mounting Strategy', 'Competitor Bench Benchmarking', 'ROI Tracking'] },
  { r: 10, title: 'Modular vs Fixed Workbench: Build Comparison', slug: '/competitor-analysis', kw: 'modular workbench vs fixed', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Use Cases', wk: 19, h2s: ['When Modular Wins', 'Cost-of-Ownership Breakdown', 'Reconfiguration Strategy', 'Long-Term Stiffness Trade-Offs', 'Tools for Bench Layout Planning'] },
  { r: 11, title: 'How to Set Up a Workshop (Step-by-Step)', slug: '/how-to-set-up', kw: 'how to set up a workshop', vol: 100, kd: 15, wc: '1,500-2,000', intent: 'Informational', cat: 'Tutorials', wk: 21, h2s: ['Shop Layout Basics', 'Power and Lighting', 'Dust Collection', 'Bench Placement', 'Tool Inventory'] },
  { r: 12, title: 'Workbench Accessories API: Developer Guide', slug: '/api-guide', kw: 'workbench accessories api', vol: 100, kd: 15, wc: '2,000-2,500', intent: 'Informational', cat: 'Tutorials', wk: 23, h2s: ['API Overview', 'Authentication Setup', 'Available Endpoints', 'Rate Limits', 'Building a Custom Workbench Configurator'] },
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
    { name: 'Foundation', weeks: '1-6', articles: ['How to Build a Modular Workbench', 'Best Workbenches 2026', 'Workbench Plans PDF'], focus: 'Publish pillar + high-volume tutorials' },
    { name: 'Expansion', weeks: '7-14', articles: ['Free Plans', 'Weight Calculator', 'Rockler Review', 'Kreg Review'], focus: 'Plans & reviews for commercial intent' },
    { name: 'Authority', weeks: '15-24', articles: ['Dimensions That Matter', 'For Pro Shops', 'Modular vs Fixed', 'How to Set Up', 'API Guide'], focus: 'Depth content + long-tail' },
  ],
}

const INTERLINKS = [
  { from: 'How to Build (#1)', to: 'Dimensions (#8)', anchor: 'key dimensions to know' },
  { from: 'How to Build (#1)', to: 'Workbench Plans PDF (#3)', anchor: 'download a starter plan' },
  { from: 'Best Workbenches (#2)', to: 'Rockler (#6)', anchor: 'Rockler workbench review' },
  { from: 'Best Workbenches (#2)', to: 'Free Plans (#4)', anchor: 'free alternatives' },
  { from: 'For Pro Shops (#9)', to: 'Weight Calc (#5)', anchor: 'calculate workbench load' },
  { from: 'Modular vs Fixed (#10)', to: 'Dimensions (#8)', anchor: 'dimensions that matter' },
  { from: 'How to Set Up (#11)', to: 'How to Build (#1)', anchor: 'complete workbench guide' },
  { from: 'API Guide (#12)', to: 'Weight Calc (#5)', anchor: 'workbench load formula' },
]

const PRODUCT_LINKS = [
  { from: 'How to Build (#1)', to: '/features/modular-workbench', cta: 'See how Acme ships modular workbenches' },
  { from: 'Best Workbenches (#2)', to: '/features/modular-workbench', cta: 'Try the Acme starter workbench' },
  { from: 'For Pro Shops (#9)', to: '/solutions/pro-shops', cta: 'Built for professional shops' },
  { from: 'Weight Calc (#5)', to: '/pricing', cta: 'Start with the Acme starter kit' },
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
        <div className="flex items-center gap-2"><div className="w-5 h-5 bg-blue-600 rounded flex items-center justify-center"><span className="text-[10px] font-black text-white">A</span></div><span className="text-gray-500">{BRAND.name}</span><span className="text-gray-300">|</span><span>Content Cluster Plan</span></div>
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
          <div className="flex items-center gap-6"><div className="flex items-center gap-2 text-gray-500"><FileText className="w-4 h-4" /><span className="text-sm font-semibold">Documents</span></div><div className="h-4 w-[1px] bg-gray-200" /><div className="flex items-center gap-2"><div className="w-6 h-6 rounded-lg bg-blue-600 flex items-center justify-center"><span className="text-white font-bold text-xs">A</span></div><span className="text-sm font-bold">Content Cluster — {TOPIC.primary}</span></div></div>
          <button onClick={() => window.print()} className="flex items-center gap-2 px-6 py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-black transition-all shadow-lg active:scale-95"><Printer className="w-4 h-4" />Download PDF</button>
        </div>
      </header>
      <main className="report-container">

{/* PAGE 1: COVER + KEYWORD RESEARCH + SILO ARCHITECTURE */}
<PW pg={1} noHF>
  <div className="h-full flex flex-col relative -m-[0.4in] p-[0.4in]">
    <div className="space-y-5 relative z-10">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-4"><div className="w-14 h-14 rounded-2xl flex items-center justify-center shadow-2xl print:shadow-none bg-gradient-to-br from-blue-600 to-cyan-500"><span className="text-white font-black text-2xl">A</span></div><div><div className="text-xl font-black tracking-tighter text-gray-900 uppercase">{BRAND.name}</div><div className="text-[11px] font-bold text-gray-400 uppercase tracking-[0.2em]">{BRAND.tagline}</div></div></div>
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
  <SH title="Article Briefs (7-12)" sub="Continued — reviews, use cases, and technical content" icon={BookOpen} />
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
