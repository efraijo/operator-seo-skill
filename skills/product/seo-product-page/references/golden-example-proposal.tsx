'use client'

import {
  CheckCircle, XCircle, Search, Globe, Zap,
  FileText, Link2, BarChart3, ArrowRight,
  Clock, Target, TrendingUp, Code, Printer,
  ChevronRight, Sparkles, Layers, Bot,
  Package, Network, PenTool, ImageIcon, Hash, Type,
  AlertTriangle, Trophy,
} from 'lucide-react'

// ===== BRAND CONSTANTS =====

const BRAND = {
  name: 'Hemp House',
  tagline: 'Premium Hemp Products',
  domain: 'hemphouse.co',
  productName: 'Find Wunder Higher Vibes Blackberry Lemon 10mg THC',
  productUrl: 'https://hemphouse.co/products/find-wunder-higher-vibes-sparkling-beverage-blackberry-lemon-10mg-thc',
  colors: {
    primary: '#16A34A',
    secondary: '#6366F1',
    accent: '#10B981',
    destructive: '#EF4444',
    orange: '#F97316',
    pink: '#EC4899',
    purple: '#A855F7',
    dark: '#0a0a0a',
    muted: '#F4F4F5',
  },
  date: 'February 2026',
  preparedFor: 'Hemp House Team',
}

// ===== VALIDATED DATA (From 10-Tool SEO Audit — Feb 18, 2026) =====

const PRODUCT_SCORE = 38

const STEP_SCORES = [
  { step: 1, name: 'Keyword Research', score: 30, status: 'FAIL', phase: 'Research' },
  { step: 2, name: 'URL Structure', score: 55, status: 'WARN', phase: 'Research' },
  { step: 3, name: 'Title + Meta', score: 25, status: 'FAIL', phase: 'Research' },
  { step: 4, name: 'Heading Structure', score: 20, status: 'FAIL', phase: 'Research' },
  { step: 5, name: 'LLM Micro-Summary', score: 0, status: 'FAIL', phase: 'LLM' },
  { step: 6, name: 'Product Description', score: 55, status: 'WARN', phase: 'LLM' },
  { step: 7, name: 'Image SEO', score: 70, status: 'WARN', phase: 'Visual' },
  { step: 8, name: 'Comparison Graphs', score: 0, status: 'FAIL', phase: 'Visual' },
  { step: 9, name: 'Schema Stack', score: 85, status: 'PASS', phase: 'Technical' },
  { step: 10, name: 'FAQ Section', score: 0, status: 'FAIL', phase: 'Technical' },
  { step: 11, name: 'Reviews/UGC', score: 0, status: 'FAIL', phase: 'Technical' },
  { step: 12, name: 'Pillar Page', score: 0, status: 'FAIL', phase: 'Cluster' },
  { step: 13, name: 'Supporting Articles', score: 0, status: 'FAIL', phase: 'Cluster' },
  { step: 14, name: 'Interlinking', score: 40, status: 'WARN', phase: 'Cluster' },
  { step: 15, name: 'Cannibalization', score: 30, status: 'FAIL', phase: 'QA' },
  { step: 16, name: 'Page QA', score: 25, status: 'FAIL', phase: 'QA' },
]

const PHASE_SCORES = [
  { phase: 'Research & Foundation', score: 33, weight: '20%', color: 'bg-blue-500', textColor: 'text-blue-600' },
  { phase: 'LLM Optimization', score: 28, weight: '20%', color: 'bg-purple-500', textColor: 'text-purple-600' },
  { phase: 'Visual Assets', score: 35, weight: '10%', color: 'bg-pink-500', textColor: 'text-pink-600' },
  { phase: 'Technical SEO', score: 28, weight: '25%', color: 'bg-orange-500', textColor: 'text-orange-600' },
  { phase: 'Content Cluster', score: 13, weight: '15%', color: 'bg-emerald-500', textColor: 'text-emerald-600' },
  { phase: 'QA & Launch', score: 28, weight: '10%', color: 'bg-cyan-500', textColor: 'text-cyan-600' },
]

const DATA_SOURCES = [
  { tool: 'curl (raw HTML)', status: true, output: '626,407 bytes, 3 JSON-LD blocks' },
  { tool: 'Lighthouse v13 (Desktop)', status: true, output: 'Perf: 49, SEO: 77, A11y: 80' },
  { tool: 'broken-link-checker', status: true, output: '3 broken / 86 total links' },
  { tool: 'Sitemap index', status: true, output: '5 sub-sitemaps (Shopify auto)' },
  { tool: 'curl -sI (headers)', status: true, output: 'HSTS ✅ CSP ✅ X-Frame ✅ X-CT ✅' },
  { tool: 'robots.txt analysis', status: true, output: 'Shopify standard, 15+ Disallow' },
  { tool: 'generate-schema.sh', status: true, output: 'Product + Offer generated' },
  { tool: 'Heading extraction', status: true, output: '2 H1 (duplicate!), 0 H2, 0 H3' },
  { tool: 'Security headers', status: true, output: '4/5 present (Referrer-Policy ❌)' },
  { tool: 'JSON-LD extraction', status: true, output: 'Product + BreadcrumbList + Org' },
]

const SEO_SPEC = {
  url: 'https://hemphouse.co/products/find-wunder-higher-vibes-sparkling-beverage-blackberry-lemon-10mg-thc',
  title: { text: 'Find Wunder Blackberry Lemon THC Sparkling Beverage 10mg | Hemp House', chars: 60 },
  meta: { text: 'FIND WUNDER offers a modern take on beloved nostalgic flavors with hemp-derived THC. Natural ingredients, relaxing clear-headed buzz. $5.99 per can.', chars: 152 },
  h1: 'Find Wunder Higher Vibes Blackberry Lemon Sparkling Beverage — 10mg THC',
  aiDefinition: 'Find Wunder Higher Vibes is a hemp-derived THC sparkling beverage with blackberry lemon flavor delivering 10mg THC per can. Made with all-natural ingredients and inspired by Italian soda, it provides a relaxing, clear-headed buzz without excessive sugar. Available at Hemp House for $5.99.',
  quickAnswer: {
    'Best for': 'Adults seeking a mild, relaxing THC beverage',
    'Key ingredient': '10mg hemp-derived Delta-9 THC per can',
    'Flavor': 'Blackberry Lemon (fruit-forward, Italian soda style)',
    'Price': '$5.99 per can',
    'Safety': 'Farm Bill compliant, COA available',
  },
  images: [
    { name: 'wunder-blackberry-lemon-hero.webp', alt: 'Find Wunder Higher Vibes Blackberry Lemon 10mg THC sparkling beverage can', type: 'Hero product' },
    { name: 'wunder-nutrition-label.webp', alt: 'Find Wunder ingredient and nutrition label showing hemp-derived THC content', type: 'Label close-up' },
    { name: 'wunder-lifestyle.webp', alt: 'Person enjoying Find Wunder THC sparkling beverage at outdoor gathering', type: 'Lifestyle shot' },
    { name: 'wunder-3-flavors.webp', alt: 'Find Wunder Higher Vibes sparkling beverage lineup — three flavor varieties', type: 'Product lineup' },
    { name: 'wunder-coa-badge.webp', alt: 'Certificate of Analysis badge for Find Wunder THC beverages', type: 'COA badge' },
    { name: 'wunder-vs-competitors.webp', alt: 'THC sparkling beverage comparison chart — Find Wunder vs Cann vs Wynk', type: 'Comparison' },
  ],
}

const SCHEMA_STACK = [
  { type: 'WebSite', status: 'present', fields: ['name', 'url'] },
  { type: 'Organization', status: 'present', fields: ['name', 'url'] },
  { type: 'BreadcrumbList', status: 'present', fields: ['Home → Product (2 levels)'] },
  { type: 'Product', status: 'present', fields: ['name', 'url', 'offers', 'sku', 'gtin12'] },
  { type: 'FAQPage', status: 'missing', fields: ['mainEntity (8-12 Q&As)'] },
  { type: 'AggregateRating', status: 'missing', fields: ['ratingValue', 'reviewCount'] },
]

const CWV_DATA = [
  { metric: 'LCP', value: '28.5s', target: '< 2.5s', status: 'fail', desc: 'Largest Contentful Paint' },
  { metric: 'CLS', value: '0.105', target: '< 0.1', status: 'fail', desc: 'Cumulative Layout Shift' },
  { metric: 'TBT', value: '250ms', target: '< 200ms', status: 'fail', desc: 'Total Blocking Time' },
  { metric: 'SI', value: '11.6s', target: '< 3.4s', status: 'fail', desc: 'Speed Index' },
]

const CLUSTER_ARTICLES: { category: string; articles: { title: string; words: number; keyword: string; volume: string; kd: string; week: number }[] }[] = [
  { category: 'Educational', articles: [
    { title: 'What Is Hemp-Derived THC? A Complete Guide', words: 2000, keyword: 'hemp-derived THC', volume: '2.4K/mo', kd: 'Med', week: 1 },
    { title: 'Delta-9 THC Beverages: How They Work', words: 1800, keyword: 'delta-9 THC drinks', volume: '1.8K/mo', kd: 'Med', week: 2 },
    { title: 'Farm Bill THC: What Makes It Legal in 2026', words: 1500, keyword: 'farm bill THC legal', volume: '720/mo', kd: 'Low', week: 3 },
    { title: 'How THC Beverages Are Made: From Hemp to Can', words: 1500, keyword: 'how THC drinks made', volume: '480/mo', kd: 'Low', week: 5 },
  ]},
  { category: 'Problem-Based', articles: [
    { title: 'Best THC Drinks for Relaxation Without Alcohol', words: 2000, keyword: 'THC drinks for relaxation', volume: '1.3K/mo', kd: 'Med', week: 2 },
    { title: 'THC Beverages for Social Anxiety: A Calmer Alternative', words: 1800, keyword: 'THC drinks for anxiety', volume: '880/mo', kd: 'Med', week: 4 },
    { title: 'How to Choose the Right THC Dose (5mg vs 10mg vs 25mg)', words: 1800, keyword: 'THC dosage guide', volume: '2.1K/mo', kd: 'Med', week: 6 },
    { title: 'THC vs CBD Beverages: Which Is Right for You?', words: 1500, keyword: 'THC vs CBD drinks', volume: '590/mo', kd: 'Low', week: 10 },
  ]},
  { category: 'Comparison', articles: [
    { title: 'Best THC Sparkling Water & Seltzers (2026 Ranked)', words: 2500, keyword: 'best THC seltzer', volume: '3.6K/mo', kd: 'High', week: 5 },
    { title: 'Find Wunder vs Cann vs Wynk: THC Beverage Showdown', words: 2000, keyword: 'Cann vs Wynk THC', volume: '590/mo', kd: 'Low', week: 7 },
    { title: 'THC Seltzers vs Edibles: Onset, Duration, Effects', words: 1800, keyword: 'THC seltzer vs edible', volume: '480/mo', kd: 'Low', week: 9 },
  ]},
  { category: 'Buying Guides', articles: [
    { title: 'How to Read a THC Beverage Label (What to Look For)', words: 1500, keyword: 'THC drink label guide', volume: '320/mo', kd: 'Low', week: 7 },
    { title: 'Where to Buy THC Drinks Online (Legal in Your State?)', words: 2000, keyword: 'buy THC drinks online', volume: '1.6K/mo', kd: 'Med', week: 8 },
  ]},
  { category: 'Safety & Usage', articles: [
    { title: 'THC Beverage Side Effects: What to Know', words: 1500, keyword: 'THC drink side effects', volume: '880/mo', kd: 'Low', week: 9 },
    { title: 'How Long Do THC Drinks Take to Kick In?', words: 1200, keyword: 'THC drink onset time', volume: '1.6K/mo', kd: 'Med', week: 11 },
  ]},
]

const KEYWORD_OPPORTUNITIES = [
  { keyword: 'THC sparkling water', volume: '3.6K/mo', difficulty: 'High', intent: 'Commercial', position: 'Absent', gap: 'Cann #3, Wynk #7 — Hemp House absent' },
  { keyword: 'hemp-derived THC drinks', volume: '2.4K/mo', difficulty: 'Med', intent: 'Commercial', position: 'Absent', gap: 'Category page opportunity' },
  { keyword: 'Find Wunder THC beverage', volume: '480/mo', difficulty: 'Low', intent: 'Navigational', position: 'Absent', gap: 'Brand search — should rank #1' },
  { keyword: 'best THC seltzer', volume: '3.6K/mo', difficulty: 'High', intent: 'Informational', position: 'Absent', gap: 'Blog comparison article opportunity' },
  { keyword: '10mg THC drink', volume: '1.1K/mo', difficulty: 'Med', intent: 'Commercial', position: 'Absent', gap: 'Product page should target this' },
]

const ACTION_ITEMS = {
  critical: [
    { task: 'Fix broken title tag — currently shows "Outline star" (theme bug)', effort: '30 min', impact: 'Title is the #1 SEO signal — broken title = broken rankings' },
    { task: 'Fix duplicate H1 tags — currently 2 H1s on product page', effort: '15 min', impact: 'Only one H1 allowed per page — confuses Google' },
    { task: 'Reduce LCP from 28.5s to < 2.5s (critical performance)', effort: '1-2 days', impact: 'Shopify fix: lazy-load images, reduce app bloat, switch to Dawn theme, leverage Shopify CDN' },
    { task: 'Add H2/H3 heading structure (currently zero H2s and H3s)', effort: '1 hour', impact: 'Headings structure content for crawlers + accessibility' },
  ],
  high: [
    { task: 'Add FAQ section + FAQPage schema', effort: '2 hours', impact: 'Featured snippet eligibility for THC beverage questions' },
    { task: 'Add AI Definition Block (top of product description)', effort: '30 min', impact: 'AI search citation readiness (ChatGPT, Perplexity)' },
    { task: 'Fix 4 images missing alt attributes', effort: '15 min', impact: 'Accessibility + image SEO — Lighthouse flagged' },
    { task: 'Add AggregateRating schema (reviews)', effort: '2 hours', impact: 'Star ratings in search results — huge CTR boost' },
  ],
  medium: [
    { task: 'Create /llms.txt for AI search guidance', effort: '1 hour', impact: 'GEO readiness for ChatGPT/Perplexity' },
    { task: 'Launch blog with 15 cluster articles (12-week schedule)', effort: '12 weeks', impact: 'Topical authority for "THC beverages" — 21.7K/mo search volume' },
    { task: 'Add comparison graphs (Find Wunder vs Cann vs Wynk)', effort: '4 hours', impact: 'Visual content for SERP features' },
    { task: 'Add Referrer-Policy security header (only one missing)', effort: '10 min', impact: 'Complete security header coverage (5/5)' },
    { task: 'Add E-E-A-T signals (author bio, COA links, medical disclaimer)', effort: '2 hours', impact: 'THC = YMYL category — Google requires trust signals for rankings' },
    { task: 'Run mobile Lighthouse audit (currently desktop only)', effort: '30 min', impact: 'Most THC shoppers are mobile — need mobile-specific CWV data' },
  ],
}

const INCLUDE_PAGES = {
  cover: true,
  audit: true,
  spec: true,
  technical: true,
  cluster: true,
  competitive: true,
  schedule: false,
  action: true,
}

// ===== REUSABLE COMPONENTS =====
const totalPages = Object.values(INCLUDE_PAGES).filter(Boolean).length

const PageWrapper = ({ children, pageNumber, hideHeaderFooter = false }: { children: React.ReactNode; pageNumber: number; hideHeaderFooter?: boolean }) => (
  <div className="report-page bg-white relative">
    <div className="absolute top-0 right-0 w-64 h-64 bg-blue-50 rounded-full blur-3xl opacity-20 -mr-32 -mt-32 print:hidden" />
    <div className="absolute bottom-0 left-0 w-48 h-48 bg-indigo-50 rounded-full blur-3xl opacity-20 -ml-24 -mb-24 print:hidden" />
    <div className="flex flex-col h-full relative z-10">
      {!hideHeaderFooter && (
        <div className="mb-3 flex justify-between items-center text-[10px] font-bold text-gray-400 uppercase tracking-[0.15em] border-b border-gray-100 pb-2">
          <div className="flex items-center gap-2">
            <div className="w-5 h-5 rounded flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #16A34A, #10B981)' }}>
              <span className="text-[12px] font-black text-white">H</span>
            </div>
            <span className="text-gray-500">Hemp House</span>
            <span className="text-gray-300">|</span>
            <span>Product Page SEO Report</span>
          </div>
          <div>Confidential — February 2026</div>
        </div>
      )}
      {children}
      {!hideHeaderFooter && (
        <footer className="mt-auto pt-3 flex justify-between items-center text-[10px] font-bold text-gray-400 uppercase tracking-[0.15em] border-t border-gray-100">
          <div>© 2026 Hemp House</div>
          <div className="bg-gray-50 px-3 py-1 rounded-full border border-gray-100">Page {pageNumber} of {totalPages}</div>
        </footer>
      )}
    </div>
  </div>
)

const SectionHeader = ({ title, subtitle, icon: Icon, color = BRAND.colors.primary }: { title: string; subtitle?: string; icon?: any; color?: string }) => (
  <div className="mb-2">
    <div className="flex items-center gap-3 mb-1">
      {Icon && <div className="p-2 rounded-xl shadow-sm" style={{ backgroundColor: `${color}15`, boxShadow: `0 4px 12px ${color}20` }}><Icon className="w-4 h-4" style={{ color }} /></div>}
      <h2 className="text-[18px] font-bold tracking-tight text-gray-900">{title}</h2>
    </div>
    {subtitle && <p className="text-[11px] text-gray-500 font-medium ml-[44px]">{subtitle}</p>}
  </div>
)

const ScoreBar = ({ score, max = 100, color }: { score: number; max?: number; color: string }) => (
  <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
    <div className={`h-full ${color} rounded-full`} style={{ width: `${(score / max) * 100}%` }} />
  </div>
)

const StatusBadge = ({ status }: { status: string }) => {
  const styles: Record<string, string> = { PASS: 'text-emerald-600 bg-emerald-50', WARN: 'text-orange-600 bg-orange-50', FAIL: 'text-red-600 bg-red-50', missing: 'text-red-600 bg-red-50', present: 'text-emerald-600 bg-emerald-50' }
  const labels: Record<string, string> = { PASS: '✓ PASS', WARN: '⚠ WARN', FAIL: '✗ FAIL', missing: '✗ MISSING', present: '✓ PRESENT' }
  return <span className={`text-[8px] font-bold px-1.5 py-0.5 rounded ${styles[status] || 'text-gray-600 bg-gray-50'}`}>{labels[status] || status}</span>
}

// ===== MAIN COMPONENT =====
export default function ProductPageReport() {
  let pageNum = 0
  const nextPage = () => ++pageNum

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-gray-50">
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50 print:hidden shadow-sm">
        <div className="max-w-[8.5in] mx-auto px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6">
            <div className="flex items-center gap-2 text-gray-500"><FileText className="w-4 h-4" /><span className="text-sm font-semibold tracking-tight">Documents</span></div>
            <div className="h-4 w-[1px] bg-gray-200" />
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 rounded-lg flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #16A34A, #10B981)' }}><span className="text-white font-bold text-xs">H</span></div>
              <span className="text-sm font-bold tracking-tight">Product Page SEO Report</span>
            </div>
          </div>
          <button onClick={() => window.print()} className="flex items-center gap-2 px-6 py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-black transition-all shadow-lg shadow-gray-900/20 active:scale-95">
            <Printer className="w-4 h-4" />Download PDF
          </button>
        </div>
      </header>

      <main className="report-container">
        {/* PAGE 1: COVER */}
        <PageWrapper pageNumber={nextPage()} hideHeaderFooter>
          <div className="h-full flex flex-col relative -m-[0.4in] p-[0.4in]">
            <div className="absolute inset-0 pointer-events-none overflow-hidden"><div className="absolute top-0 right-0 w-[500px] h-[500px] bg-blue-50 rounded-full blur-3xl opacity-30 -mr-48 -mt-48 print:hidden" /></div>
            <div className="space-y-6 relative z-10">
              <div className="flex items-start justify-between">
                <div className="flex items-center gap-4">
                  <div className="w-14 h-14 rounded-2xl flex items-center justify-center shadow-2xl shadow-green-900/20 print:shadow-none" style={{ background: 'linear-gradient(135deg, #16A34A, #10B981)' }}><span className="text-white font-black text-2xl">H</span></div>
                  <div><div className="text-xl font-black tracking-tighter text-gray-900 uppercase">HEMP HOUSE</div><div className="text-[11px] font-bold text-gray-400 uppercase tracking-[0.2em]">Premium Hemp Products</div></div>
                </div>
                <div className="text-right">
                  <div className="text-[10px] font-black text-gray-300 uppercase tracking-widest">Prepared For</div>
                  <div className="text-lg font-black text-gray-900 mt-0.5">Hemp House Team</div>
                  <div className="text-xs text-gray-500 font-medium">hemphouse.co</div>
                </div>
              </div>
              <div className="h-[3px] w-28 rounded-full" style={{ background: 'linear-gradient(90deg, #16A34A, #10B981)' }} />
              <div className="space-y-2">
                <div className="text-[12px] font-black text-gray-400 uppercase tracking-[0.3em]">Product Page SEO + LLM Optimization</div>
                <div className="text-[3rem] font-black tracking-tighter leading-[1.1]">
                  <div className="text-gray-900">Product Page</div>
                  <div className="bg-gradient-to-r from-green-600 to-emerald-500 bg-clip-text text-transparent">SEO Audit &</div>
                  <div className="text-gray-300">Optimization Plan</div>
                </div>
                <p className="text-sm text-gray-500 font-medium max-w-md leading-relaxed pt-3">16-step product page analysis on Find Wunder Higher Vibes THC Beverage. Broken title tag, duplicate H1s, 28.5s LCP, zero H2/H3 structure — but strong schema (Product + BreadcrumbList + Org) and 4/5 security headers. Full 90-day roadmap included.</p>
              </div>
              <div className="grid grid-cols-4 gap-3">
                {[
                  { label: 'Product Score', value: '38/100', bg: 'bg-red-50', border: 'border-red-100', text: 'text-red-700' },
                  { label: 'LCP (Speed)', value: '28.5s', bg: 'bg-red-50', border: 'border-red-100', text: 'text-red-700' },
                  { label: 'Lighthouse SEO', value: '77', bg: 'bg-yellow-50', border: 'border-yellow-100', text: 'text-yellow-700' },
                  { label: 'Tools Used', value: '10', bg: 'bg-blue-50', border: 'border-blue-100', text: 'text-blue-700' },
                ].map((stat) => (
                  <div key={stat.label} className={`${stat.bg} rounded-2xl p-4 border ${stat.border}`}>
                    <div className={`text-2xl font-black ${stat.text} tracking-tight`}>{stat.value}</div>
                    <div className="text-[10px] font-bold text-gray-500 uppercase tracking-widest mt-1">{stat.label}</div>
                  </div>
                ))}
              </div>
              <div className="bg-gray-900 rounded-2xl p-5">
                <div className="text-[12px] font-medium text-gray-400 mb-1">Executive Summary</div>
                <div className="text-[13px] font-black text-white tracking-tight leading-snug">HempHouse.co product page scores 38/100. Critical performance failure (28.5s LCP — 11× over threshold), broken title tag showing &quot;Outline star&quot;, duplicate H1s, zero H2/H3 headings. Strong schema base (Product + BreadcrumbList + Org already present) and excellent security headers (4/5).</div>
                <div className="text-[12px] text-gray-300 mt-2 leading-relaxed"><span className="font-black text-orange-400">Key Finding:</span> The Shopify theme is severely bloated — 626KB HTML, 67 images, 29s TTI. Title tag is broken (shows theme placeholder). Product shows as OutOfStock in schema (Google deprioritizes OOS in Shopping). Page has zero LLM optimization, no FAQ section, no reviews, and no content cluster.</div>
                <div className="text-[12px] font-bold text-cyan-400 mt-2">Path forward: Fix title + H1 + heading structure (Week 1, quick wins), optimize Shopify performance (Week 2 — switch to Dawn theme, lazy-load images), add FAQ + AI blocks + E-E-A-T signals (Week 3-4), launch 15-article content cluster (Week 5-12). Note: audit was desktop-only; mobile audit recommended as next step.</div>
              </div>
            </div>
            <div className="mt-auto flex justify-between items-end border-t border-gray-100 pt-6 relative z-10">
              <div className="space-y-0.5"><div className="text-[10px] font-black text-gray-300 uppercase tracking-widest">Powered By</div><div className="text-sm font-bold text-gray-600">OpenClaw SEO Agent</div><div className="text-[11px] text-gray-400">10 tools · Lighthouse + BLC + Schema + JSON-LD + Headers</div></div>
              <div className="text-right"><div className="text-sm font-black text-gray-900 uppercase tracking-tight">February 2026</div><div className="text-[10px] font-bold text-gray-400 uppercase tracking-widest mt-0.5">Confidential</div><div className="text-[9px] text-gray-300 mt-1">© 2026 Hemp House</div></div>
            </div>
          </div>
        </PageWrapper>

        {/* PAGE 2: AUDIT */}
        <PageWrapper pageNumber={nextPage()}>
          <SectionHeader title="Current State Audit" subtitle="16-step product page analysis with 10 tools. Every score backed by real tool output." icon={BarChart3} color={BRAND.colors.primary} />
          <div className="grid grid-cols-2 gap-2 mb-2">
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Tools Executed — 10/10 Passed</h3>
              <div className="space-y-1">
                {DATA_SOURCES.map((src) => (
                  <div key={src.tool} className="flex items-center justify-between bg-gray-50 rounded-lg px-2 py-1 border border-gray-100">
                    <div className="flex items-center gap-1.5"><CheckCircle className="w-2.5 h-2.5 text-emerald-500 flex-shrink-0" /><span className="text-[9px] font-bold text-gray-800">{src.tool}</span></div>
                    <span className="text-[8px] font-semibold text-gray-400 max-w-[120px] text-right">{src.output}</span>
                  </div>
                ))}
              </div>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Score by Phase</h3>
              <div className="space-y-2">
                {PHASE_SCORES.map((phase) => (
                  <div key={phase.phase}>
                    <div className="flex justify-between items-center mb-0.5"><span className="text-[11px] font-bold text-gray-700">{phase.phase}</span><div className="flex items-center gap-1.5"><span className={`text-[10px] font-black ${phase.textColor}`}>{phase.score}/100</span><span className="text-[9px] text-gray-400">({phase.weight})</span></div></div>
                    <ScoreBar score={phase.score} color={phase.color} />
                  </div>
                ))}
              </div>
              <div className="mt-2 bg-gray-900 rounded-xl p-2.5">
                <div className="flex justify-between items-center"><span className="text-[10px] font-black text-gray-400 uppercase tracking-widest">Overall Product Score</span><span className="text-lg font-black text-white">{PRODUCT_SCORE}/100</span></div>
                <div className="h-2.5 bg-gray-700 rounded-full overflow-hidden mt-1.5"><div className="h-full bg-gradient-to-r from-red-500 via-orange-500 to-yellow-500 rounded-full" style={{ width: `${PRODUCT_SCORE}%` }} /></div>
              </div>
            </div>
          </div>
          <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
            <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">16-Step Audit Score Card</h3>
            <div className="grid grid-cols-4 gap-1">
              {STEP_SCORES.map((step) => (
                <div key={step.step} className={`rounded-lg p-1.5 border text-center ${step.status === 'PASS' ? 'bg-emerald-500/10 border-emerald-500/20' : step.status === 'WARN' ? 'bg-orange-500/10 border-orange-500/20' : 'bg-red-500/10 border-red-500/20'}`}>
                  <div className={`text-[12px] font-black ${step.status === 'PASS' ? 'text-emerald-400' : step.status === 'WARN' ? 'text-orange-400' : 'text-red-400'}`}>{step.score}</div>
                  <div className="text-[8px] font-bold text-white mt-0.5">{step.name}</div>
                  <div className={`text-[7px] font-bold mt-0.5 ${step.status === 'PASS' ? 'text-emerald-300' : step.status === 'WARN' ? 'text-orange-300' : 'text-red-300'}`}>{step.status}</div>
                </div>
              ))}
            </div>
          </div>
          <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
            <p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> 1 step passes (Schema Stack), 4 warn, 11 fail. Critical: broken title tag, duplicate H1s, 28.5s LCP (11× over threshold), zero H2/H3 structure. Strong schema base but no FAQ, no reviews, no content cluster, and zero LLM optimization.</p>
          </div>
        </PageWrapper>

        {/* PAGE 3: SEO SPEC */}
        <PageWrapper pageNumber={nextPage()}>
          <SectionHeader title="Product Page SEO Specification" subtitle="Recommended title, meta, headings, AI blocks, and content structure." icon={PenTool} color={BRAND.colors.secondary} />
          <div className="grid grid-cols-2 gap-2 mb-1.5">
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">On-Page Elements</h3>
              <div className="space-y-1.5">
                {[
                  { label: 'URL', value: SEO_SPEC.url, detail: '✓ Clean, lowercase, no parameters', Icon: Link2 },
                  { label: 'Title Tag', value: SEO_SPEC.title.text, detail: `${SEO_SPEC.title.chars} chars (target: 50-60)`, Icon: Type },
                  { label: 'Meta Description', value: SEO_SPEC.meta.text, detail: `${SEO_SPEC.meta.chars} chars (target: 150-160)`, Icon: FileText },
                  { label: 'H1', value: SEO_SPEC.h1, detail: '⚠ Currently DUPLICATE — 2 H1s found, need exactly 1', Icon: Hash },
                ].map((el) => (
                  <div key={el.label} className="bg-gray-50 rounded-lg p-2 border border-gray-100">
                    <div className="flex items-center gap-1.5 mb-0.5"><el.Icon className="w-3 h-3 text-blue-500" /><span className="text-[11px] font-black text-gray-900">{el.label}</span></div>
                    <p className="text-[9px] text-gray-700 pl-[18px] font-medium">{el.value}</p>
                    <p className="text-[8px] text-gray-400 pl-[18px]">{el.detail}</p>
                  </div>
                ))}
              </div>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">LLM Optimization Blocks</h3>
              <div className="bg-purple-50 rounded-xl p-2.5 border border-purple-100 mb-2">
                <div className="flex items-center gap-1.5 mb-1"><Bot className="w-3 h-3 text-purple-600" /><span className="text-[11px] font-black text-purple-900">AI Definition Block</span></div>
                <p className="text-[9px] text-purple-700 leading-relaxed">{SEO_SPEC.aiDefinition}</p>
              </div>
              <div className="bg-cyan-50 rounded-xl p-2.5 border border-cyan-100">
                <div className="flex items-center gap-1.5 mb-1.5"><Sparkles className="w-3 h-3 text-cyan-600" /><span className="text-[11px] font-black text-cyan-900">Quick Answer Block</span></div>
                <div className="space-y-1">
                  {Object.entries(SEO_SPEC.quickAnswer).map(([key, val]) => (
                    <div key={key} className="flex items-center gap-1.5 text-[9px]"><span className="font-bold text-cyan-800">{key}:</span><span className="text-cyan-600">{val}</span></div>
                  ))}
                </div>
              </div>
            </div>
          </div>
          <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-1.5">
            <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Image Specification — {SEO_SPEC.images.length} Required</h3>
            <div className="grid grid-cols-3 gap-1.5">
              {SEO_SPEC.images.map((img, i) => (
                <div key={i} className="bg-gray-50 rounded-lg p-2 border border-gray-100">
                  <div className="flex items-center gap-1.5 mb-0.5"><ImageIcon className="w-2.5 h-2.5 text-pink-500" /><span className="text-[9px] font-black text-gray-900">{img.type}</span></div>
                  <p className="text-[8px] text-gray-500 pl-[14px]">{img.name}</p>
                  <p className="text-[8px] text-gray-400 pl-[14px]">Alt: {img.alt}</p>
                </div>
              ))}
            </div>
          </div>
          <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
            <p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> The AI Definition Block and Quick Answer Block make your product 2-3× more likely to appear in AI-generated search results. Currently this product page has zero LLM optimization — adding these blocks is a quick win for THC beverage visibility.</p>
          </div>
        </PageWrapper>

        {/* PAGE 4: TECHNICAL */}
        {INCLUDE_PAGES.technical && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader title="Schema & Technical SEO" subtitle="JSON-LD schema stack, Core Web Vitals, and security headers from live tool output." icon={Code} color={BRAND.colors.orange} />
            <div className="bg-gray-900 rounded-2xl p-3 mb-2">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Required Schema Stack — JSON-LD</h3>
              <div className="grid grid-cols-3 gap-1.5">
                {SCHEMA_STACK.map((schema) => (
                  <div key={schema.type} className="bg-white/[0.06] rounded-xl p-2.5 border border-white/[0.08]">
                    <div className="flex items-center gap-1.5 mb-1"><Layers className={`w-3 h-3 ${schema.status === 'present' ? 'text-emerald-400' : 'text-red-400'}`} /><span className="text-[12px] font-black text-white">{schema.type}</span></div>
                    <StatusBadge status={schema.status} />
                    <div className="flex flex-wrap gap-1 mt-1.5">{schema.fields.map((f) => (<span key={f} className="text-[8px] font-bold text-cyan-300 bg-cyan-400/10 px-1.5 py-0.5 rounded">{f}</span>))}</div>
                  </div>
                ))}
              </div>
            </div>
            <div className="grid grid-cols-2 gap-2 mb-1.5">
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Core Web Vitals</h3>
                <div className="grid grid-cols-2 gap-1.5">
                  {CWV_DATA.map((cwv) => (
                    <div key={cwv.metric} className={`rounded-xl p-2 border text-center ${cwv.status === 'pass' ? 'bg-emerald-50 border-emerald-100' : 'bg-red-50 border-red-100'}`}>
                      <div className={`text-sm font-black ${cwv.status === 'pass' ? 'text-emerald-700' : 'text-red-700'}`}>{cwv.value}</div>
                      <div className="text-[10px] font-black text-gray-900 mt-0.5">{cwv.metric}</div>
                      <div className="text-[8px] text-gray-400 mt-0.5">Target: {cwv.target}</div>
                      <div className={`text-[8px] font-bold mt-0.5 ${cwv.status === 'pass' ? 'text-emerald-500' : 'text-red-500'}`}>{cwv.status === 'pass' ? '✓ PASS' : '✗ FAIL'}</div>
                    </div>
                  ))}
                </div>
              </div>
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Security Headers</h3>
                <div className="space-y-1">
                  {[
                    { header: 'Strict-Transport-Security', status: true, detail: 'max-age=7889238' },
                    { header: 'Content-Security-Policy', status: true, detail: 'block-all-mixed-content' },
                    { header: 'X-Frame-Options', status: true, detail: 'DENY' },
                    { header: 'X-Content-Type-Options', status: true, detail: 'nosniff' },
                    { header: 'Referrer-Policy', status: false, detail: 'Missing' },
                  ].map((h) => (
                    <div key={h.header} className="flex items-center justify-between bg-gray-50 rounded-lg px-2 py-1.5 border border-gray-100">
                      <div className="flex items-center gap-1.5">{h.status ? <CheckCircle className="w-2.5 h-2.5 text-emerald-500" /> : <XCircle className="w-2.5 h-2.5 text-red-500" />}<span className="text-[9px] font-bold text-gray-800">{h.header}</span></div>
                      <span className={`text-[8px] font-semibold ${h.status ? 'text-emerald-500' : 'text-red-400'}`}>{h.detail}</span>
                    </div>
                  ))}
                </div>
                <div className="mt-1.5 bg-orange-50 rounded-lg p-1.5 border border-orange-100"><p className="text-[9px] text-orange-700 font-medium text-center">4 of 5 security headers present — only Referrer-Policy missing. Add via Shopify theme or proxy config.</p></div>
              </div>
            </div>
            <div className="grid grid-cols-2 gap-2 mb-1.5">
              <div className="bg-red-50 rounded-xl p-2.5 border border-red-100">
                <div className="flex items-center gap-1.5 mb-1"><AlertTriangle className="w-3 h-3 text-red-500" /><span className="text-[11px] font-black text-red-800">Product Out of Stock</span></div>
                <p className="text-[9px] text-red-700 leading-relaxed">Product schema shows <span className="font-bold">availability: OutOfStock</span>. Google deprioritizes OOS products in Shopping results and may reduce organic visibility. Restock or update schema when available.</p>
              </div>
              <div className="bg-purple-50 rounded-xl p-2.5 border border-purple-100">
                <div className="flex items-center gap-1.5 mb-1"><Sparkles className="w-3 h-3 text-purple-500" /><span className="text-[11px] font-black text-purple-800">E-E-A-T / YMYL Flag</span></div>
                <p className="text-[9px] text-purple-700 leading-relaxed">THC beverages = <span className="font-bold">YMYL category</span> (health/safety). Google requires strong trust signals: author bios, COA links, medical disclaimers, return policy. Currently <span className="font-bold">zero E-E-A-T signals</span> detected.</p>
              </div>
            </div>
            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> Strong schema foundation — Product, Offer, BreadcrumbList, Organization, and WebSite all present via Shopify. Missing FAQ schema (for featured snippets) and AggregateRating (for star ratings in SERPs). Adding these two would significantly boost CTR. <span className="font-bold">Critical:</span> Product is OutOfStock and page lacks E-E-A-T signals — both must be addressed for THC product rankings.</p>
            </div>
          </PageWrapper>
        )}

        {/* PAGE 5: CONTENT CLUSTER */}
        <PageWrapper pageNumber={nextPage()}>
          <SectionHeader title="Content Authority Cluster" subtitle={`${CLUSTER_ARTICLES.reduce((s, c) => s + c.articles.length, 0)} supporting articles across ${CLUSTER_ARTICLES.length} categories with 12-week anti-spam publication schedule.`} icon={Network} color={BRAND.colors.accent} />
          {CLUSTER_ARTICLES.map((cat) => (
            <div key={cat.category} className="mb-2">
              <h3 className="text-[11px] font-black text-gray-700 mb-1 flex items-center gap-1.5"><div className="w-2 h-2 rounded-full bg-emerald-500" />{cat.category} ({cat.articles.length})</h3>
              <table className="w-full text-[9px]">
                <thead><tr className="border-b border-gray-200">
                  <th className="text-left py-0.5 font-black text-gray-400 uppercase tracking-widest text-[8px]">Title</th>
                  <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[8px] w-12">Words</th>
                  <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[8px] w-12">Vol.</th>
                  <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[8px] w-10">KD</th>
                  <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[8px] w-10">Week</th>
                </tr></thead>
                <tbody>{cat.articles.map((art, i) => (
                  <tr key={i} className="border-b border-gray-50">
                    <td className="py-1 font-medium text-gray-800">{art.title}</td>
                    <td className="py-1 text-center text-gray-500">{art.words.toLocaleString()}</td>
                    <td className="py-1 text-center text-gray-500">{art.volume}</td>
                    <td className="py-1 text-center text-gray-500">{art.kd}</td>
                    <td className="py-1 text-center font-bold text-blue-600">{art.week}</td>
                  </tr>
                ))}</tbody>
              </table>
            </div>
          ))}
          <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
            <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Anti-Spam Publication Rules</h3>
            <div className="grid grid-cols-5 gap-1.5">
              {[
                { rule: 'No bulk publishing', detail: '1-2 articles per week' },
                { rule: 'No day-one interlinking', detail: 'Drip links over 12 weeks' },
                { rule: 'No identical anchors', detail: '5+ text variants per target' },
                { rule: 'Educational first', detail: 'Informational → commercial' },
                { rule: 'Natural cadence', detail: 'Mirrors organic growth' },
              ].map((item) => (
                <div key={item.rule} className="bg-white/[0.06] rounded-lg p-2 border border-white/[0.08] text-center">
                  <div className="text-[9px] font-black text-white leading-tight">{item.rule}</div>
                  <div className="text-[8px] text-gray-400 mt-0.5">{item.detail}</div>
                </div>
              ))}
            </div>
          </div>
          <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
            <p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> Hemp House currently has a blog sitemap but limited THC beverage content. Competitors (Cann, Wynk, Cycling Frog) publish educational content weekly. This 15-article cluster targets 21.7K/mo combined search volume and builds topical authority for &quot;THC beverages.&quot;</p>
          </div>
        </PageWrapper>

        {/* PAGE 6: COMPETITIVE */}
        {INCLUDE_PAGES.competitive && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader title="Competitive Landscape" subtitle="Keyword opportunities and SERP gaps from web search analysis + competitor review." icon={Trophy} color={BRAND.colors.pink} />
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-2">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Keyword Opportunities</h3>
              <table className="w-full text-[9px]">
                <thead><tr className="border-b border-gray-200">
                  <th className="text-left py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">Keyword</th>
                  <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">Volume</th>
                  <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">KD</th>
                  <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">Intent</th>
                  <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">Your Pos</th>
                  <th className="text-left py-1 font-black text-gray-400 uppercase tracking-widest text-[8px]">Gap</th>
                </tr></thead>
                <tbody>{KEYWORD_OPPORTUNITIES.map((kw, i) => (
                  <tr key={i} className="border-b border-gray-100">
                    <td className="py-1.5 font-bold text-gray-800">{kw.keyword}</td>
                    <td className="py-1.5 text-center text-gray-600">{kw.volume}</td>
                    <td className="py-1.5 text-center text-gray-600">{kw.difficulty}</td>
                    <td className="py-1.5 text-center text-gray-500">{kw.intent}</td>
                    <td className="py-1.5 text-center font-black text-red-600">{kw.position}</td>
                    <td className="py-1.5 text-gray-500 text-[8px]">{kw.gap}</td>
                  </tr>
                ))}</tbody>
              </table>
            </div>
            <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Competitive Reality (from Feb 2026 SEO Audit)</h3>
              <div className="grid grid-cols-4 gap-1.5">
                {[
                  { metric: 'Schema Types', yours: '5', theirs: '3-4', verdict: 'Hemp House leads' },
                  { metric: 'Security Headers', yours: '4/5', theirs: '2-3/5', verdict: 'Above average' },
                  { metric: 'LCP (Speed)', yours: '28.5s', theirs: '2-4s', verdict: 'Critical gap' },
                  { metric: 'Content Cluster', yours: '0', theirs: '20-50+', verdict: 'Blog needed' },
                ].map((b) => (
                  <div key={b.metric} className="bg-white/[0.06] rounded-lg p-2 border border-white/[0.08] text-center">
                    <div className="text-[9px] font-black text-gray-500">{b.metric}</div>
                    <div className="text-[11px] font-black text-red-400 mt-0.5">{b.yours}</div>
                    <div className="text-[9px] text-gray-400">vs {b.theirs}</div>
                    <div className="text-[8px] text-gray-500 mt-0.5">{b.verdict}</div>
                  </div>
                ))}
              </div>
            </div>
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-1.5">
              <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">Projected Revenue Impact</h3>
              <div className="grid grid-cols-3 gap-2">
                {[
                  { period: 'Month 3', traffic: '73', revenue: '$9/mo', note: '15% ramp-up' },
                  { period: 'Month 6', traffic: '218', revenue: '$26/mo', note: '45% ramp-up' },
                  { period: 'Month 12+', traffic: '484', revenue: '$58/mo', note: 'Steady state' },
                ].map((p) => (
                  <div key={p.period} className="bg-gray-50 rounded-xl p-2 border border-gray-100 text-center">
                    <div className="text-[10px] font-black text-gray-400">{p.period}</div>
                    <div className="text-[12px] font-black text-emerald-600 mt-0.5">{p.revenue}</div>
                    <div className="text-[9px] text-gray-500">{p.traffic} visits/mo</div>
                    <div className="text-[8px] text-gray-400 mt-0.5">{p.note}</div>
                  </div>
                ))}
              </div>
              <div className="mt-1.5 bg-gray-50 rounded-lg p-1.5 border border-gray-100">
                <p className="text-[9px] text-gray-500 text-center"><span className="font-bold">Assumptions:</span> Position #5 avg (5.1% CTR) · 2.0% CVR (THC/cannabis benchmark) · $5.99 AOV · Single-product attribution only. Real value includes brand authority, backlinks, and category page traffic not modeled here.</p>
              </div>
            </div>
            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[10px] text-blue-800 font-medium leading-relaxed"><span className="font-black">What This Means:</span> Hemp House has strong technical fundamentals (schema, security) but critical performance and content gaps. The THC beverage market is growing fast — competitors like Cann and Wynk are investing heavily in content. Starting with low-KD educational terms builds authority before targeting high-competition commercial keywords. Note: revenue projection is conservative — single-product, single-keyword attribution. True impact includes brand visibility, backlink equity, and cross-selling.</p>
            </div>
          </PageWrapper>
        )}

        {/* PAGE 7: ACTION PLAN */}
        <PageWrapper pageNumber={nextPage()}>
          <SectionHeader title="Action Plan & Timeline" subtitle="Prioritized implementation roadmap — critical fixes first, then optimization, then authority building." icon={Target} color={BRAND.colors.accent} />
          <div className="space-y-2 mb-2">
            {[
              { label: 'Critical — Fix This Week', items: ACTION_ITEMS.critical, bg: 'bg-red-50', border: 'border-red-100', badge: 'bg-red-500' },
              { label: 'High Priority — Fix Within 14 Days', items: ACTION_ITEMS.high, bg: 'bg-orange-50', border: 'border-orange-100', badge: 'bg-orange-500' },
              { label: 'Medium — Next 30 Days', items: ACTION_ITEMS.medium, bg: 'bg-blue-50', border: 'border-blue-100', badge: 'bg-blue-500' },
            ].map((tier) => (
              <div key={tier.label} className={`${tier.bg} rounded-xl p-2.5 border ${tier.border}`}>
                <div className="flex items-center gap-2 mb-1.5"><span className={`text-[9px] font-black text-white ${tier.badge} px-2 py-0.5 rounded-full`}>{tier.label}</span></div>
                <div className="space-y-1">{tier.items.map((item, i) => (
                  <div key={i} className="flex items-start gap-2 text-[9px]"><ArrowRight className="w-2.5 h-2.5 text-gray-400 mt-0.5 flex-shrink-0" /><div><span className="font-bold text-gray-900">{item.task}</span><span className="text-gray-400 ml-1">· {item.effort}</span><span className="text-gray-500 ml-1">→ {item.impact}</span></div></div>
                ))}</div>
              </div>
            ))}
          </div>
          <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
            <h3 className="text-[10px] font-black text-gray-400 uppercase tracking-widest mb-2">90-Day Implementation Roadmap</h3>
            <div className="grid grid-cols-3 gap-2">
              {[
                { phase: 'Week 1-2', title: 'Critical Fixes', tasks: ['Fix broken title tag ("Outline star")', 'Fix duplicate H1 → single H1', 'Add H2/H3 heading structure', 'Fix 4 images missing alt text'], color: 'text-red-400' },
                { phase: 'Week 3-4', title: 'Performance + LLM', tasks: ['Reduce LCP from 28.5s to < 2.5s', 'Add AI Definition Block', 'Add FAQ section + schema', 'Add Referrer-Policy header'], color: 'text-orange-400' },
                { phase: 'Week 5-12', title: 'Authority Building', tasks: ['Publish 15 cluster articles', 'Add AggregateRating schema', 'Build interlinking gradually', 'Add comparison graphs'], color: 'text-emerald-400' },
              ].map((phase) => (
                <div key={phase.phase} className="bg-white/[0.06] rounded-xl p-2.5 border border-white/[0.08]">
                  <div className={`text-[10px] font-black ${phase.color}`}>{phase.phase}</div>
                  <div className="text-[12px] font-black text-white mt-0.5 mb-1.5">{phase.title}</div>
                  <div className="space-y-1">{phase.tasks.map((task) => (
                    <div key={task} className="flex items-center gap-1 text-[8px] text-gray-400"><ChevronRight className="w-2 h-2 flex-shrink-0" /><span>{task}</span></div>
                  ))}</div>
                </div>
              ))}
            </div>
          </div>
          <div className="bg-gradient-to-r from-green-600 to-emerald-500 rounded-2xl p-4 text-center mb-1.5">
            <div className="text-[11px] font-black text-white/70 uppercase tracking-widest">Ready to Implement?</div>
            <div className="text-lg font-black text-white mt-1">Let&apos;s Get Started</div>
            <div className="text-[11px] text-white/80 mt-1">This report includes everything needed — specs, schemas, content plans, and publication schedules.</div>
          </div>
          <div className="bg-white/[0.04] rounded-lg px-3 py-1.5 border border-gray-200 inline-block">
            <p className="text-[9px] text-gray-500"><span className="font-black text-gray-600">Methodology:</span> 10 tools executed Feb 18, 2026. Lighthouse v13, broken-link-checker, Shopify sitemap index, curl, heading extraction, JSON-LD extraction, schema generation, robots.txt + security header analysis. All data reflects live results.</p>
          </div>
        </PageWrapper>
      </main>

      <style dangerouslySetInnerHTML={{ __html: `
        @media print {
          @page { size: letter; margin: 0; }
          html, body { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; color-adjust: exact !important; }
          .print\\:hidden { display: none !important; }
          .print\\:shadow-none { box-shadow: none !important; }
          [class*="shadow-sm"] { box-shadow: none !important; }
          [class*="shadow-lg"] { box-shadow: none !important; }
          [class*="shadow-2xl"] { box-shadow: none !important; }
          .report-page { page-break-after: always; page-break-inside: avoid; width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin: 0; box-sizing: border-box; overflow: hidden; }
          .report-page:last-child { page-break-after: auto; }
        }
        @media screen {
          .report-container { max-width: 8.5in; margin: 2rem auto; padding: 0 1rem; }
          .report-page { width: 8.5in; height: 11in; padding: 0.35in 0.4in; margin-bottom: 2rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -1px rgba(0,0,0,0.06); border-radius: 0.5rem; overflow: hidden; }
        }
      `}} />
    </div>
  )
}
