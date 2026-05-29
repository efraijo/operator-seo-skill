'use client'

import {
  Shield, AlertTriangle, CheckCircle, XCircle, Search, Globe, Zap,
  FileText, Link2, Accessibility, Eye, BarChart3, ArrowRight,
  Clock, Target, TrendingUp, Server, Lock, Code, Printer,
  ChevronRight, Activity, Gauge, Bug, ShieldCheck, Sparkles,
  ExternalLink, Image, Type, Hash, Layers, Bot, MonitorSmartphone,
  Users, BookOpen, Crosshair, Trophy, Radar, Package, Star,
  Calendar, ListChecks, Network, PenTool, ImageIcon, ShoppingCart,
} from 'lucide-react'

// ===== BRAND CONSTANTS (Replace with client brand) =====

const BRAND = {
  name: '{BRAND_NAME}',
  tagline: '{BRAND_TAGLINE}',
  domain: '{DOMAIN}',
  productName: '{PRODUCT_NAME}',
  productUrl: '{PRODUCT_URL}',
  colors: {
    primary: '#0066FF',
    secondary: '#6366F1',
    accent: '#10B981',
    destructive: '#EF4444',
    orange: '#F97316',
    pink: '#EC4899',
    purple: '#A855F7',
    dark: '#0a0a0a',
    muted: '#F4F4F5',
  },
  date: '{DATE}',
  preparedFor: '{PREPARED_FOR}',
}

// ===== VALIDATED DATA (Replace with actual tool output) =====
// CRITICAL: Every value below MUST come from a tool output file.
// Source files:
//   - research/seo/product-spec-{product}-{date}.md
//   - research/seo/product-audit-{product}-{date}.md
//   - research/seo/cluster-plan-{product}-{date}.md

const PRODUCT_SCORE = 0 // Overall product page SEO score (0-100)

const STEP_SCORES = [
  { step: 1, name: 'Keyword Research', score: 0, status: 'FAIL', phase: 'Research' },
  { step: 2, name: 'URL Structure', score: 0, status: 'FAIL', phase: 'Research' },
  { step: 3, name: 'Title + Meta', score: 0, status: 'FAIL', phase: 'Research' },
  { step: 4, name: 'Heading Structure', score: 0, status: 'FAIL', phase: 'Research' },
  { step: 5, name: 'LLM Micro-Summary', score: 0, status: 'FAIL', phase: 'LLM' },
  { step: 6, name: 'Product Description', score: 0, status: 'FAIL', phase: 'LLM' },
  { step: 7, name: 'Image SEO', score: 0, status: 'FAIL', phase: 'Visual' },
  { step: 8, name: 'Comparison Graphs', score: 0, status: 'FAIL', phase: 'Visual' },
  { step: 9, name: 'Schema Stack', score: 0, status: 'FAIL', phase: 'Technical' },
  { step: 10, name: 'FAQ Section', score: 0, status: 'FAIL', phase: 'Technical' },
  { step: 11, name: 'Reviews/UGC', score: 0, status: 'FAIL', phase: 'Technical' },
  { step: 12, name: 'Pillar Page', score: 0, status: 'FAIL', phase: 'Cluster' },
  { step: 13, name: 'Supporting Articles', score: 0, status: 'FAIL', phase: 'Cluster' },
  { step: 14, name: 'Interlinking', score: 0, status: 'FAIL', phase: 'Cluster' },
  { step: 15, name: 'Cannibalization', score: 0, status: 'FAIL', phase: 'QA' },
  { step: 16, name: 'Page QA', score: 0, status: 'FAIL', phase: 'QA' },
]

const PHASE_SCORES = [
  { phase: 'Research & Foundation', score: 0, weight: '20%', color: 'bg-blue-500', textColor: 'text-blue-600' },
  { phase: 'LLM Optimization', score: 0, weight: '20%', color: 'bg-purple-500', textColor: 'text-purple-600' },
  { phase: 'Visual Assets', score: 0, weight: '10%', color: 'bg-pink-500', textColor: 'text-pink-600' },
  { phase: 'Technical SEO', score: 0, weight: '25%', color: 'bg-orange-500', textColor: 'text-orange-600' },
  { phase: 'Content Cluster', score: 0, weight: '15%', color: 'bg-emerald-500', textColor: 'text-emerald-600' },
  { phase: 'QA & Launch', score: 0, weight: '10%', color: 'bg-cyan-500', textColor: 'text-cyan-600' },
]

const DATA_SOURCES = [
  { tool: 'Apify Ahrefs (keywords)', status: true, output: '{keyword_count} keywords analyzed' },
  { tool: 'Apify SERP (PAA + features)', status: true, output: '{paa_count} PAA questions, {serp_features}' },
  { tool: 'web_fetch (Firecrawl)', status: true, output: '{word_count} words, rendered markdown' },
  { tool: 'curl (raw HTML)', status: true, output: '{html_size} bytes, {schema_count} JSON-LD blocks' },
  { tool: 'Lighthouse v13', status: true, output: 'Perf: {perf}, SEO: {seo_score}, A11y: {a11y}' },
  { tool: 'broken-link-checker', status: true, output: '{broken_count} broken / {total_links} total' },
  { tool: 'pa11y (WCAG2AA)', status: true, output: '{a11y_errors} errors, {a11y_warnings} warnings' },
  { tool: 'sitemap-generator', status: true, output: '{pages_discovered} pages discovered' },
  { tool: 'extract-headings.sh', status: true, output: '{cannibalization_issues} duplicates found' },
]

const SEO_SPEC = {
  url: '{PRODUCT_URL}',
  title: { text: '{TITLE_TAG}', chars: 0 },
  meta: { text: '{META_DESCRIPTION}', chars: 0 },
  h1: '{H1_TEXT}',
  aiDefinition: '{AI_DEFINITION_BLOCK}',
  quickAnswer: {
    bestFor: '{BEST_FOR}',
    keyIngredient: '{KEY_INGREDIENT}',
    dosage: '{DOSAGE}',
    safety: '{SAFETY}',
    timeToResults: '{TIME_TO_RESULTS}',
  },
  images: [
    { name: '{img1_filename}', alt: '{img1_alt}', type: 'Hero product' },
    { name: '{img2_filename}', alt: '{img2_alt}', type: 'Label close-up' },
    { name: '{img3_filename}', alt: '{img3_alt}', type: 'Ingredient callout' },
    { name: '{img4_filename}', alt: '{img4_alt}', type: 'Lifestyle' },
    { name: '{img5_filename}', alt: '{img5_alt}', type: 'Certification' },
    { name: '{img6_filename}', alt: '{img6_alt}', type: 'Comparison chart' },
  ],
}

const SCHEMA_STACK = [
  { type: 'Product', status: 'missing', fields: ['name', 'brand', 'description', 'image', 'sku'] },
  { type: 'Offer', status: 'missing', fields: ['price', 'priceCurrency', 'availability', 'url'] },
  { type: 'FAQPage', status: 'missing', fields: ['mainEntity (6-12 Q&As)'] },
  { type: 'BreadcrumbList', status: 'missing', fields: ['itemListElement (3+ levels)'] },
  { type: 'AggregateRating', status: 'missing', fields: ['ratingValue', 'reviewCount', 'bestRating'] },
]

const CWV_DATA = [
  { metric: 'LCP', value: '{lcp}', target: '< 2.5s', status: 'fail', desc: 'Largest Contentful Paint' },
  { metric: 'CLS', value: '{cls}', target: '< 0.1', status: 'fail', desc: 'Cumulative Layout Shift' },
  { metric: 'TBT', value: '{tbt}', target: '< 200ms', status: 'fail', desc: 'Total Blocking Time' },
  { metric: 'SI', value: '{si}', target: '< 3.4s', status: 'fail', desc: 'Speed Index' },
]

const CLUSTER_ARTICLES: {
  category: string
  articles: { title: string; url: string; words: number; keyword: string; volume: string; kd: string; week: number }[]
}[] = [
  {
    category: 'Educational',
    articles: [
      { title: '{article_title}', url: '/{path}/', words: 1500, keyword: '{kw}', volume: '{vol}', kd: '{kd}', week: 1 },
    ],
  },
  {
    category: 'Problem-Based',
    articles: [
      { title: '{article_title}', url: '/{path}/', words: 1500, keyword: '{kw}', volume: '{vol}', kd: '{kd}', week: 3 },
    ],
  },
  {
    category: 'Comparison',
    articles: [
      { title: '{article_title}', url: '/{path}/', words: 2000, keyword: '{kw}', volume: '{vol}', kd: '{kd}', week: 5 },
    ],
  },
  {
    category: 'Buying Guides',
    articles: [
      { title: '{article_title}', url: '/{path}/', words: 2000, keyword: '{kw}', volume: '{vol}', kd: '{kd}', week: 7 },
    ],
  },
  {
    category: 'Safety/Usage',
    articles: [
      { title: '{article_title}', url: '/{path}/', words: 1200, keyword: '{kw}', volume: '{vol}', kd: '{kd}', week: 9 },
    ],
  },
]

const KEYWORD_OPPORTUNITIES = [
  { keyword: '{keyword}', volume: '{vol}', difficulty: '{kd}', intent: '{intent}', position: '{pos}', gap: '{gap}' },
]

const ACTION_ITEMS = {
  critical: [
    { task: '{task}', effort: '{effort}', impact: '{impact}' },
  ],
  high: [
    { task: '{task}', effort: '{effort}', impact: '{impact}' },
  ],
  medium: [
    { task: '{task}', effort: '{effort}', impact: '{impact}' },
  ],
}

// ===== CONDITIONAL PAGE FLAGS =====
// Set these based on data density — the coordinator decides which pages to include

const INCLUDE_PAGES = {
  cover: true,           // Always
  audit: true,           // Always
  spec: true,            // Always
  technical: true,       // If CWV/schema/security issues warrant full page
  cluster: true,         // Always
  competitive: false,    // If 3+ competitors with keyword gap data
  schedule: false,       // If cluster >15 articles
  action: true,          // Always
}

// ===== REUSABLE COMPONENTS =====

const totalPages = Object.values(INCLUDE_PAGES).filter(Boolean).length

const PageWrapper = ({
  children,
  pageNumber,
  hideHeaderFooter = false,
}: {
  children: React.ReactNode
  pageNumber: number
  hideHeaderFooter?: boolean
}) => (
  <div className="report-page bg-white relative">
    <div className="absolute top-0 right-0 w-64 h-64 bg-blue-50 rounded-full blur-3xl opacity-20 -mr-32 -mt-32 print:hidden" />
    <div className="absolute bottom-0 left-0 w-48 h-48 bg-indigo-50 rounded-full blur-3xl opacity-20 -ml-24 -mb-24 print:hidden" />

    <div className="flex flex-col h-full relative z-10">
      {!hideHeaderFooter && (
        <div className="mb-3 flex justify-between items-center text-[8px] font-bold text-gray-400 uppercase tracking-[0.15em] border-b border-gray-100 pb-2">
          <div className="flex items-center gap-2">
            <div className="w-5 h-5 rounded flex items-center justify-center" style={{ background: `linear-gradient(135deg, ${BRAND.colors.primary}, #00D4FF)` }}>
              <span className="text-[10px] font-black text-white">{BRAND.name[0]}</span>
            </div>
            <span className="text-gray-500">{BRAND.name}</span>
            <span className="text-gray-300">|</span>
            <span>Product Page SEO Report</span>
          </div>
          <div>Confidential — {BRAND.date}</div>
        </div>
      )}

      {children}

      {!hideHeaderFooter && (
        <div className="mt-auto pt-3 flex justify-between items-center text-[8px] font-bold text-gray-400 uppercase tracking-[0.15em] border-t border-gray-100">
          <div>© {new Date().getFullYear()} {BRAND.name}</div>
          <div className="bg-gray-50 px-3 py-1 rounded-full border border-gray-100">
            Page {pageNumber} of {totalPages}
          </div>
        </div>
      )}
    </div>
  </div>
)

const SectionHeader = ({
  title,
  subtitle,
  icon: Icon,
  color = BRAND.colors.primary,
}: {
  title: string
  subtitle?: string
  icon?: any
  color?: string
}) => (
  <div className="mb-2">
    <div className="flex items-center gap-3 mb-1">
      {Icon && (
        <div
          className="p-2 rounded-xl shadow-sm"
          style={{ backgroundColor: `${color}15`, boxShadow: `0 4px 12px ${color}20` }}
        >
          <Icon className="w-4 h-4" style={{ color }} />
        </div>
      )}
      <h2 className="text-[18px] font-bold tracking-tight text-gray-900">{title}</h2>
    </div>
    {subtitle && (
      <p className="text-[11px] text-gray-500 font-medium ml-[44px]">{subtitle}</p>
    )}
  </div>
)

const ScoreBar = ({ score, max = 100, color }: { score: number; max?: number; color: string }) => (
  <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
    <div className={`h-full ${color} rounded-full`} style={{ width: `${(score / max) * 100}%` }} />
  </div>
)

const StatusBadge = ({ status }: { status: string }) => {
  const styles = {
    PASS: 'text-emerald-600 bg-emerald-50',
    WARN: 'text-orange-600 bg-orange-50',
    FAIL: 'text-red-600 bg-red-50',
    missing: 'text-red-600 bg-red-50',
    present: 'text-emerald-600 bg-emerald-50',
    partial: 'text-orange-600 bg-orange-50',
  }[status] || 'text-gray-600 bg-gray-50'
  const label = {
    PASS: '✓ PASS', WARN: '⚠ WARN', FAIL: '✗ FAIL',
    missing: '✗ MISSING', present: '✓ PRESENT', partial: '⚠ PARTIAL',
  }[status] || status
  return <span className={`text-[6px] font-bold px-1.5 py-0.5 rounded ${styles}`}>{label}</span>
}

// ===== MAIN COMPONENT =====

export default function ProductPageReport() {
  let pageNum = 0
  const nextPage = () => ++pageNum

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-100 to-gray-50">
      {/* Control Bar (Screen Only) */}
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50 print:hidden shadow-sm">
        <div className="max-w-[8.5in] mx-auto px-8 py-3 flex items-center justify-between">
          <div className="flex items-center gap-6">
            <div className="flex items-center gap-2 text-gray-500">
              <FileText className="w-4 h-4" />
              <span className="text-sm font-semibold tracking-tight">Documents</span>
            </div>
            <div className="h-4 w-[1px] bg-gray-200" />
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 rounded-lg flex items-center justify-center" style={{ background: `linear-gradient(135deg, ${BRAND.colors.primary}, #00D4FF)` }}>
                <span className="text-white font-bold text-xs">{BRAND.name[0]}</span>
              </div>
              <span className="text-sm font-bold tracking-tight">Product Page SEO Report</span>
            </div>
          </div>
          <button
            onClick={() => window.print()}
            className="flex items-center gap-2 px-6 py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-black transition-all shadow-lg shadow-gray-900/20 active:scale-95"
          >
            <Printer className="w-4 h-4" />
            Download PDF
          </button>
        </div>
      </header>

      <main className="report-container">

        {/* ==================== PAGE 1: COVER ==================== */}
        {INCLUDE_PAGES.cover && (
          <PageWrapper pageNumber={nextPage()} hideHeaderFooter>
            <div className="h-full flex flex-col relative -m-[0.4in] p-[0.4in]">
              <div className="absolute inset-0 pointer-events-none overflow-hidden">
                <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-blue-50 rounded-full blur-3xl opacity-30 -mr-48 -mt-48 print:hidden" />
              </div>

              <div className="space-y-6 relative z-10">
                {/* Logo + Recipient */}
                <div className="flex items-start justify-between">
                  <div className="flex items-center gap-4">
                    <div className="w-14 h-14 rounded-2xl flex items-center justify-center shadow-2xl shadow-blue-900/20 print:shadow-none" style={{ background: `linear-gradient(135deg, ${BRAND.colors.primary}, #00D4FF)` }}>
                      <span className="text-white font-black text-2xl">{BRAND.name[0]}</span>
                    </div>
                    <div>
                      <div className="text-xl font-black tracking-tighter text-gray-900 uppercase">{BRAND.name}</div>
                      <div className="text-[9px] font-bold text-gray-400 uppercase tracking-[0.2em]">{BRAND.tagline}</div>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-[8px] font-black text-gray-300 uppercase tracking-widest">Prepared For</div>
                    <div className="text-lg font-black text-gray-900 mt-0.5">{BRAND.preparedFor}</div>
                    <div className="text-xs text-gray-500 font-medium">{BRAND.domain}</div>
                  </div>
                </div>

                <div className="h-[3px] w-28 rounded-full" style={{ background: `linear-gradient(90deg, ${BRAND.colors.primary}, #00D4FF)` }} />

                {/* Title */}
                <div className="space-y-2">
                  <div className="text-[10px] font-black text-gray-400 uppercase tracking-[0.3em]">Product Page SEO + LLM Optimization</div>
                  <div className="text-[3rem] font-black tracking-tighter leading-[1.1]">
                    <div className="text-gray-900">{BRAND.productName}</div>
                    <div className="bg-gradient-to-r from-blue-500 to-cyan-500 bg-clip-text text-transparent">SEO Audit &</div>
                    <div className="text-gray-300">Optimization Plan</div>
                  </div>
                  <p className="text-sm text-gray-500 font-medium max-w-md leading-relaxed pt-3">
                    16-step product page analysis across keyword research, LLM optimization, visual assets, technical SEO, content clustering, and QA. Includes content authority cluster plan with anti-spam publication schedule.
                  </p>
                </div>

                {/* Key Stats */}
                <div className="grid grid-cols-4 gap-3">
                  {[
                    { label: 'Product Score', value: `${PRODUCT_SCORE}/100`, bg: PRODUCT_SCORE >= 70 ? 'bg-emerald-50' : PRODUCT_SCORE >= 40 ? 'bg-orange-50' : 'bg-red-50', border: PRODUCT_SCORE >= 70 ? 'border-emerald-100' : PRODUCT_SCORE >= 40 ? 'border-orange-100' : 'border-red-100', text: PRODUCT_SCORE >= 70 ? 'text-emerald-700' : PRODUCT_SCORE >= 40 ? 'text-orange-700' : 'text-red-700' },
                    { label: 'Steps Passing', value: `${STEP_SCORES.filter(s => s.status === 'PASS').length}/16`, bg: 'bg-blue-50', border: 'border-blue-100', text: 'text-blue-700' },
                    { label: 'Cluster Articles', value: `${CLUSTER_ARTICLES.reduce((s, c) => s + c.articles.length, 0)}`, bg: 'bg-purple-50', border: 'border-purple-100', text: 'text-purple-700' },
                    { label: 'Tools Used', value: `${DATA_SOURCES.length}`, bg: 'bg-cyan-50', border: 'border-cyan-100', text: 'text-cyan-700' },
                  ].map((stat) => (
                    <div key={stat.label} className={`${stat.bg} rounded-2xl p-4 border ${stat.border}`}>
                      <div className={`text-2xl font-black ${stat.text} tracking-tight`}>{stat.value}</div>
                      <div className="text-[8px] font-bold text-gray-500 uppercase tracking-widest mt-1">{stat.label}</div>
                    </div>
                  ))}
                </div>

                {/* Executive Summary */}
                <div className="bg-gray-900 rounded-2xl p-5">
                  <div className="text-[10px] font-medium text-gray-400 mb-1">Executive Summary</div>
                  <div className="text-[13px] font-black text-white tracking-tight leading-snug">
                    {/* REPLACE: 1-2 sentence summary of key findings */}
                    {BRAND.productName} scores {PRODUCT_SCORE}/100 on product page SEO health. Key gaps identified across schema implementation, LLM optimization, and content authority — actionable 90-day roadmap included.
                  </div>
                  <div className="text-[10px] font-bold text-cyan-400 mt-2">
                    Path forward: Fix critical issues (Week 1), implement schema + AI blocks (Week 2-3), launch content cluster (Week 4-12).
                  </div>
                </div>
              </div>

              {/* Cover Footer */}
              <div className="mt-auto flex justify-between items-end border-t border-gray-100 pt-6 relative z-10">
                <div className="space-y-0.5">
                  <div className="text-[8px] font-black text-gray-300 uppercase tracking-widest">Powered By</div>
                  <div className="text-sm font-bold text-gray-600">OpenClaw SEO Agent</div>
                  <div className="text-[9px] text-gray-400">{DATA_SOURCES.length} tools · Ahrefs + SERP + Lighthouse + Schema</div>
                </div>
                <div className="text-right">
                  <div className="text-sm font-black text-gray-900 uppercase tracking-tight">{BRAND.date}</div>
                  <div className="text-[8px] font-bold text-gray-400 uppercase tracking-widest mt-0.5">Confidential</div>
                  <div className="text-[7px] text-gray-300 mt-1">© {new Date().getFullYear()} {BRAND.name}</div>
                </div>
              </div>
            </div>
          </PageWrapper>
        )}

        {/* ==================== PAGE 2: CURRENT STATE AUDIT ==================== */}
        {INCLUDE_PAGES.audit && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Current State Audit"
              subtitle={`16-step product page analysis with ${DATA_SOURCES.length} tools. Every score backed by real tool output.`}
              icon={BarChart3}
              color={BRAND.colors.primary}
            />

            {/* Two Column: Tools + Phase Scores */}
            <div className="grid grid-cols-2 gap-2 mb-2">
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  Tools Executed — {DATA_SOURCES.filter(d => d.status).length}/{DATA_SOURCES.length} Passed
                </h3>
                <div className="space-y-1">
                  {DATA_SOURCES.map((src) => (
                    <div key={src.tool} className="flex items-center justify-between bg-gray-50 rounded-lg px-2 py-1 border border-gray-100">
                      <div className="flex items-center gap-1.5">
                        {src.status ? <CheckCircle className="w-2.5 h-2.5 text-emerald-500 flex-shrink-0" /> : <XCircle className="w-2.5 h-2.5 text-red-500 flex-shrink-0" />}
                        <span className="text-[7px] font-bold text-gray-800">{src.tool}</span>
                      </div>
                      <span className="text-[6px] font-semibold text-gray-400 max-w-[120px] text-right">{src.output}</span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  Score by Phase
                </h3>
                <div className="space-y-2">
                  {PHASE_SCORES.map((phase) => (
                    <div key={phase.phase}>
                      <div className="flex justify-between items-center mb-0.5">
                        <span className="text-[9px] font-bold text-gray-700">{phase.phase}</span>
                        <div className="flex items-center gap-1.5">
                          <span className={`text-[8px] font-black ${phase.textColor}`}>{phase.score}/100</span>
                          <span className="text-[7px] text-gray-400">({phase.weight})</span>
                        </div>
                      </div>
                      <ScoreBar score={phase.score} color={phase.color} />
                    </div>
                  ))}
                </div>
                <div className="mt-2 bg-gray-900 rounded-xl p-2.5">
                  <div className="flex justify-between items-center">
                    <span className="text-[8px] font-black text-gray-400 uppercase tracking-widest">Overall Product Score</span>
                    <span className="text-lg font-black text-white">{PRODUCT_SCORE}/100</span>
                  </div>
                  <div className="h-2.5 bg-gray-700 rounded-full overflow-hidden mt-1.5">
                    <div className="h-full bg-gradient-to-r from-red-500 via-orange-500 to-yellow-500 rounded-full" style={{ width: `${PRODUCT_SCORE}%` }} />
                  </div>
                </div>
              </div>
            </div>

            {/* 16-Step Score Card */}
            <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                16-Step Audit Score Card
              </h3>
              <div className="grid grid-cols-4 gap-1">
                {STEP_SCORES.map((step) => (
                  <div key={step.step} className={`rounded-lg p-1.5 border text-center ${
                    step.status === 'PASS' ? 'bg-emerald-500/10 border-emerald-500/20' :
                    step.status === 'WARN' ? 'bg-orange-500/10 border-orange-500/20' :
                    'bg-red-500/10 border-red-500/20'
                  }`}>
                    <div className={`text-[10px] font-black ${
                      step.status === 'PASS' ? 'text-emerald-400' :
                      step.status === 'WARN' ? 'text-orange-400' :
                      'text-red-400'
                    }`}>{step.score}</div>
                    <div className="text-[6px] font-bold text-white mt-0.5">{step.name}</div>
                    <div className={`text-[5px] font-bold mt-0.5 ${
                      step.status === 'PASS' ? 'text-emerald-300' :
                      step.status === 'WARN' ? 'text-orange-300' :
                      'text-red-300'
                    }`}>{step.status}</div>
                  </div>
                ))}
              </div>
            </div>

            {/* What This Means */}
            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[8px] text-blue-800 font-medium leading-relaxed">
                <span className="font-black">What This Means:</span> Your product page was evaluated against 16 industry-standard SEO + LLM optimization criteria. Each step has specific, measurable requirements — the score reflects how well your current page meets them. Steps marked FAIL have the biggest impact on search visibility and AI citation.
              </p>
            </div>
          </PageWrapper>
        )}

        {/* ==================== PAGE 3: SEO SPEC ==================== */}
        {INCLUDE_PAGES.spec && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Product Page SEO Specification"
              subtitle="Recommended title, meta, headings, AI blocks, and content structure based on keyword research and competitor analysis."
              icon={PenTool}
              color={BRAND.colors.secondary}
            />

            {/* Two Column: Title/Meta + AI Blocks */}
            <div className="grid grid-cols-2 gap-2 mb-1.5">
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  On-Page Elements
                </h3>
                <div className="space-y-1.5">
                  {[
                    { label: 'URL', value: SEO_SPEC.url, detail: 'Lowercase, hyphens, no dates', Icon: Link2 },
                    { label: 'Title Tag', value: SEO_SPEC.title.text, detail: `${SEO_SPEC.title.chars} chars (target: 50-60)`, Icon: Type },
                    { label: 'Meta Description', value: SEO_SPEC.meta.text, detail: `${SEO_SPEC.meta.chars} chars (target: 150-160)`, Icon: FileText },
                    { label: 'H1', value: SEO_SPEC.h1, detail: 'Product + primary benefit', Icon: Hash },
                  ].map((el) => (
                    <div key={el.label} className="bg-gray-50 rounded-lg p-2 border border-gray-100">
                      <div className="flex items-center gap-1.5 mb-0.5">
                        <el.Icon className="w-3 h-3 text-blue-500" />
                        <span className="text-[9px] font-black text-gray-900">{el.label}</span>
                      </div>
                      <p className="text-[7px] text-gray-700 pl-[18px] font-medium">{el.value}</p>
                      <p className="text-[6px] text-gray-400 pl-[18px]">{el.detail}</p>
                    </div>
                  ))}
                </div>
              </div>

              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  LLM Optimization Blocks
                </h3>
                <div className="bg-purple-50 rounded-xl p-2.5 border border-purple-100 mb-2">
                  <div className="flex items-center gap-1.5 mb-1">
                    <Bot className="w-3 h-3 text-purple-600" />
                    <span className="text-[9px] font-black text-purple-900">AI Definition Block</span>
                  </div>
                  <p className="text-[7px] text-purple-700 leading-relaxed">{SEO_SPEC.aiDefinition}</p>
                </div>
                <div className="bg-cyan-50 rounded-xl p-2.5 border border-cyan-100">
                  <div className="flex items-center gap-1.5 mb-1.5">
                    <Sparkles className="w-3 h-3 text-cyan-600" />
                    <span className="text-[9px] font-black text-cyan-900">Quick Answer Block</span>
                  </div>
                  <div className="space-y-1">
                    {Object.entries(SEO_SPEC.quickAnswer).map(([key, val]) => (
                      <div key={key} className="flex items-center gap-1.5 text-[7px]">
                        <span className="font-bold text-cyan-800 capitalize">{key.replace(/([A-Z])/g, ' $1').trim()}:</span>
                        <span className="text-cyan-600">{val}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* Image Spec */}
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-1.5">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                Image Specification — {SEO_SPEC.images.length} Required
              </h3>
              <div className="grid grid-cols-3 gap-1.5">
                {SEO_SPEC.images.map((img, i) => (
                  <div key={i} className="bg-gray-50 rounded-lg p-2 border border-gray-100">
                    <div className="flex items-center gap-1.5 mb-0.5">
                      <ImageIcon className="w-2.5 h-2.5 text-pink-500" />
                      <span className="text-[7px] font-black text-gray-900">{img.type}</span>
                    </div>
                    <p className="text-[6px] text-gray-500 pl-[14px]">{img.name}</p>
                    <p className="text-[6px] text-gray-400 pl-[14px]">Alt: {img.alt}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* What This Means */}
            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[8px] text-blue-800 font-medium leading-relaxed">
                <span className="font-black">What This Means:</span> The AI Definition Block and Quick Answer Block are designed to be cited by AI systems (Google AI Overviews, ChatGPT, Perplexity). These structured content blocks make your product 2-3× more likely to appear in AI-generated search results — a growing channel that most competitors ignore.
              </p>
            </div>
          </PageWrapper>
        )}

        {/* ==================== PAGE 4: TECHNICAL (CONDITIONAL) ==================== */}
        {INCLUDE_PAGES.technical && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Schema & Technical SEO"
              subtitle="JSON-LD schema stack, Core Web Vitals, and pre-publish QA checklist."
              icon={Code}
              color={BRAND.colors.orange}
            />

            {/* Schema Stack */}
            <div className="bg-gray-900 rounded-2xl p-3 mb-2">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                Required Schema Stack — JSON-LD
              </h3>
              <div className="grid grid-cols-3 gap-1.5">
                {SCHEMA_STACK.map((schema) => (
                  <div key={schema.type} className="bg-white/[0.06] rounded-xl p-2.5 border border-white/[0.08]">
                    <div className="flex items-center gap-1.5 mb-1">
                      <Layers className={`w-3 h-3 ${schema.status === 'present' ? 'text-emerald-400' : 'text-red-400'}`} />
                      <span className="text-[10px] font-black text-white">{schema.type}</span>
                    </div>
                    <StatusBadge status={schema.status} />
                    <div className="flex flex-wrap gap-1 mt-1.5">
                      {schema.fields.map((f) => (
                        <span key={f} className="text-[6px] font-bold text-cyan-300 bg-cyan-400/10 px-1.5 py-0.5 rounded">{f}</span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* CWV */}
            <div className="grid grid-cols-2 gap-2 mb-1.5">
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  Core Web Vitals
                </h3>
                <div className="grid grid-cols-2 gap-1.5">
                  {CWV_DATA.map((cwv) => (
                    <div key={cwv.metric} className={`rounded-xl p-2 border text-center ${cwv.status === 'pass' ? 'bg-emerald-50 border-emerald-100' : 'bg-red-50 border-red-100'}`}>
                      <div className={`text-sm font-black ${cwv.status === 'pass' ? 'text-emerald-700' : 'text-red-700'}`}>{cwv.value}</div>
                      <div className="text-[8px] font-black text-gray-900 mt-0.5">{cwv.metric}</div>
                      <div className="text-[6px] text-gray-400 mt-0.5">Target: {cwv.target}</div>
                      <div className={`text-[6px] font-bold mt-0.5 ${cwv.status === 'pass' ? 'text-emerald-500' : 'text-red-500'}`}>
                        {cwv.status === 'pass' ? '✓ PASS' : '✗ FAIL'}
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Pre-Publish QA */}
              <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none">
                <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                  Pre-Publish QA Checklist
                </h3>
                <div className="space-y-1">
                  {[
                    'Mobile friendly',
                    'Page speed < 2.5s',
                    'Schema validates',
                    'Images compressed (<150KB)',
                    'WebP/AVIF format',
                    'No broken links',
                    'Internal links present',
                    'Canonical tag set',
                    'Breadcrumbs enabled',
                    'CTA above fold',
                    'FAQs added',
                    'Reviews enabled',
                  ].map((item) => (
                    <div key={item} className="flex items-center gap-1.5 text-[7px]">
                      <div className="w-3 h-3 rounded border border-gray-300 flex items-center justify-center">
                        <span className="text-[6px] text-gray-400">?</span>
                      </div>
                      <span className="font-medium text-gray-700">{item}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[8px] text-blue-800 font-medium leading-relaxed">
                <span className="font-black">What This Means:</span> Schema markup tells Google exactly what your product is, its price, availability, and ratings — enabling rich snippets in search results (star ratings, price, availability badges). Products with rich snippets get 30% higher click-through rates.
              </p>
            </div>
          </PageWrapper>
        )}

        {/* ==================== PAGE 5: CONTENT CLUSTER ==================== */}
        {INCLUDE_PAGES.cluster && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Content Authority Cluster"
              subtitle={`${CLUSTER_ARTICLES.reduce((s, c) => s + c.articles.length, 0)} supporting articles across ${CLUSTER_ARTICLES.length} categories with 12-week anti-spam publication schedule.`}
              icon={Network}
              color={BRAND.colors.accent}
            />

            {/* Article Table by Category */}
            {CLUSTER_ARTICLES.map((cat) => (
              <div key={cat.category} className="mb-2">
                <h3 className="text-[9px] font-black text-gray-700 mb-1 flex items-center gap-1.5">
                  <div className="w-2 h-2 rounded-full bg-emerald-500" />
                  {cat.category} ({cat.articles.length})
                </h3>
                <table className="w-full text-[7px]">
                  <thead>
                    <tr className="border-b border-gray-200">
                      <th className="text-left py-0.5 font-black text-gray-400 uppercase tracking-widest text-[6px]">Title</th>
                      <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[6px] w-12">Words</th>
                      <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[6px] w-12">Vol.</th>
                      <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[6px] w-10">KD</th>
                      <th className="text-center py-0.5 font-black text-gray-400 uppercase tracking-widest text-[6px] w-10">Week</th>
                    </tr>
                  </thead>
                  <tbody>
                    {cat.articles.map((art, i) => (
                      <tr key={i} className="border-b border-gray-50">
                        <td className="py-1 font-medium text-gray-800">{art.title}</td>
                        <td className="py-1 text-center text-gray-500">{art.words.toLocaleString()}</td>
                        <td className="py-1 text-center text-gray-500">{art.volume}</td>
                        <td className="py-1 text-center text-gray-500">{art.kd}</td>
                        <td className="py-1 text-center font-bold text-blue-600">{art.week}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ))}

            {/* Anti-Spam Publication Rules */}
            <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                Anti-Spam Publication Rules
              </h3>
              <div className="grid grid-cols-5 gap-1.5">
                {[
                  { rule: 'No bulk publishing', detail: '1-2 articles per week' },
                  { rule: 'No day-one interlinking', detail: 'Drip links over 12 weeks' },
                  { rule: 'No identical anchors', detail: '5+ text variants per target' },
                  { rule: 'Educational first', detail: 'Informational → commercial → comparison' },
                  { rule: 'Natural cadence', detail: 'Mirrors organic content growth' },
                ].map((item) => (
                  <div key={item.rule} className="bg-white/[0.06] rounded-lg p-2 border border-white/[0.08] text-center">
                    <div className="text-[7px] font-black text-white leading-tight">{item.rule}</div>
                    <div className="text-[6px] text-gray-400 mt-0.5">{item.detail}</div>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[8px] text-blue-800 font-medium leading-relaxed">
                <span className="font-black">What This Means:</span> Content clusters build &quot;topical authority&quot; — Google&apos;s way of determining who the expert is on a subject. By creating 12-20 focused articles around your product&apos;s topic, you signal expertise that a single product page cannot. The anti-spam schedule prevents Google from flagging the content as manipulative.
              </p>
            </div>
          </PageWrapper>
        )}

        {/* ==================== PAGE 6: COMPETITIVE (CONDITIONAL) ==================== */}
        {INCLUDE_PAGES.competitive && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Competitive Landscape"
              subtitle="Keyword opportunities, SERP positions, and competitive gap analysis from Ahrefs + SERP data."
              icon={Trophy}
              color={BRAND.colors.pink}
            />

            {/* Keyword Opportunities Table */}
            <div className="bg-white rounded-2xl border border-gray-200 p-3 shadow-sm print:shadow-none mb-2">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                Keyword Opportunities
              </h3>
              <table className="w-full text-[7px]">
                <thead>
                  <tr className="border-b border-gray-200">
                    <th className="text-left py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">Keyword</th>
                    <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">Volume</th>
                    <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">KD</th>
                    <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">Intent</th>
                    <th className="text-center py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">Your Pos</th>
                    <th className="text-left py-1 font-black text-gray-400 uppercase tracking-widest text-[6px]">Gap</th>
                  </tr>
                </thead>
                <tbody>
                  {KEYWORD_OPPORTUNITIES.map((kw, i) => (
                    <tr key={i} className="border-b border-gray-100">
                      <td className="py-1.5 font-bold text-gray-800">{kw.keyword}</td>
                      <td className="py-1.5 text-center text-gray-600">{kw.volume}</td>
                      <td className="py-1.5 text-center text-gray-600">{kw.difficulty}</td>
                      <td className="py-1.5 text-center text-gray-500">{kw.intent}</td>
                      <td className="py-1.5 text-center font-black text-orange-600">{kw.position}</td>
                      <td className="py-1.5 text-gray-500 text-[6px]">{kw.gap}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="bg-blue-50 rounded-xl px-3 py-1.5 border border-blue-100">
              <p className="text-[8px] text-blue-800 font-medium leading-relaxed">
                <span className="font-black">What This Means:</span> These keywords represent real search demand for your product category. The &quot;Gap&quot; column shows where competitors rank and you don&apos;t — each gap is a traffic opportunity. The content cluster plan directly targets these keywords.
              </p>
            </div>
          </PageWrapper>
        )}

        {/* ==================== LAST PAGE: ACTION PLAN ==================== */}
        {INCLUDE_PAGES.action && (
          <PageWrapper pageNumber={nextPage()}>
            <SectionHeader
              title="Action Plan & Timeline"
              subtitle="Prioritized implementation roadmap based on audit findings — critical fixes first, then optimization, then authority building."
              icon={Target}
              color={BRAND.colors.accent}
            />

            {/* Action Items by Priority */}
            <div className="space-y-2 mb-2">
              {[
                { label: 'Critical — Fix This Week', items: ACTION_ITEMS.critical, bg: 'bg-red-50', border: 'border-red-100', badge: 'bg-red-500', badgeText: 'text-white' },
                { label: 'High Priority — Fix Within 14 Days', items: ACTION_ITEMS.high, bg: 'bg-orange-50', border: 'border-orange-100', badge: 'bg-orange-500', badgeText: 'text-white' },
                { label: 'Medium — Next 30 Days', items: ACTION_ITEMS.medium, bg: 'bg-blue-50', border: 'border-blue-100', badge: 'bg-blue-500', badgeText: 'text-white' },
              ].map((tier) => (
                <div key={tier.label} className={`${tier.bg} rounded-xl p-2.5 border ${tier.border}`}>
                  <div className="flex items-center gap-2 mb-1.5">
                    <span className={`text-[7px] font-black ${tier.badgeText} ${tier.badge} px-2 py-0.5 rounded-full`}>{tier.label}</span>
                  </div>
                  <div className="space-y-1">
                    {tier.items.map((item, i) => (
                      <div key={i} className="flex items-start gap-2 text-[7px]">
                        <ArrowRight className="w-2.5 h-2.5 text-gray-400 mt-0.5 flex-shrink-0" />
                        <div>
                          <span className="font-bold text-gray-900">{item.task}</span>
                          <span className="text-gray-400 ml-1">· {item.effort}</span>
                          <span className="text-gray-500 ml-1">→ {item.impact}</span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>

            {/* 90-Day Roadmap */}
            <div className="bg-gray-900 rounded-2xl p-3 mb-1.5">
              <h3 className="text-[8px] font-black text-gray-400 uppercase tracking-widest mb-2">
                90-Day Implementation Roadmap
              </h3>
              <div className="grid grid-cols-3 gap-2">
                {[
                  { phase: 'Week 1-2', title: 'Critical Fixes', tasks: ['Fix broken links', 'Add canonical tags', 'Implement schema stack', 'Add AI Definition Block'], color: 'text-red-400' },
                  { phase: 'Week 3-4', title: 'Optimization', tasks: ['Optimize images + alt tags', 'Add FAQ section + schema', 'Improve CWV (LCP < 2.5s)', 'Write product FAR description'], color: 'text-orange-400' },
                  { phase: 'Week 5-12', title: 'Authority Building', tasks: ['Publish content cluster (1-2/wk)', 'Build interlinking gradually', 'Monitor rankings + adjust', 'Enable reviews + UGC'], color: 'text-emerald-400' },
                ].map((phase) => (
                  <div key={phase.phase} className="bg-white/[0.06] rounded-xl p-2.5 border border-white/[0.08]">
                    <div className={`text-[8px] font-black ${phase.color}`}>{phase.phase}</div>
                    <div className="text-[10px] font-black text-white mt-0.5 mb-1.5">{phase.title}</div>
                    <div className="space-y-1">
                      {phase.tasks.map((task) => (
                        <div key={task} className="flex items-center gap-1 text-[6px] text-gray-400">
                          <ChevronRight className="w-2 h-2 flex-shrink-0" />
                          <span>{task}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* CTA + Methodology */}
            <div className="bg-gradient-to-r from-blue-600 to-cyan-500 rounded-2xl p-4 text-center mb-1.5">
              <div className="text-[9px] font-black text-white/70 uppercase tracking-widest">Ready to Implement?</div>
              <div className="text-lg font-black text-white mt-1">Let&apos;s Get Started</div>
              <div className="text-[9px] text-white/80 mt-1">This report includes everything needed to execute — specifications, schemas, content plans, and publication schedules.</div>
            </div>

            <div className="bg-white/[0.04] rounded-lg px-3 py-1.5 border border-gray-200 inline-block">
              <p className="text-[7px] text-gray-500">
                <span className="font-black text-gray-600">Methodology:</span> {DATA_SOURCES.length} tools executed {BRAND.date}. Core: Lighthouse v13, pa11y, broken-link-checker, sitemap-generator, Brave Search API, curl, Firecrawl. Keyword: Ahrefs Domain Analysis, Google SERP Scraper. Schema: extract + validate + generate. All data reflects live results at time of collection.
              </p>
            </div>
          </PageWrapper>
        )}
      </main>

      {/* ===== PRINT STYLES ===== */}
      <style dangerouslySetInnerHTML={{ __html: `
        @media print {
          @page { size: letter; margin: 0; }
          html, body {
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
            color-adjust: exact !important;
          }
          .print\\:hidden { display: none !important; }
          .print\\:shadow-none { box-shadow: none !important; }
          [class*="shadow-sm"] { box-shadow: none !important; }
          [class*="shadow-lg"] { box-shadow: none !important; }
          [class*="shadow-2xl"] { box-shadow: none !important; }
          .report-page {
            page-break-after: always;
            page-break-inside: avoid;
            width: 8.5in;
            height: 11in;
            padding: 0.35in 0.4in;
            margin: 0;
            box-sizing: border-box;
            overflow: hidden;
          }
          .report-page:last-child { page-break-after: auto; }
        }
        @media screen {
          .report-container {
            max-width: 8.5in;
            margin: 2rem auto;
            padding: 0 1rem;
          }
          .report-page {
            width: 8.5in;
            height: 11in;
            padding: 0.35in 0.4in;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            border-radius: 0.5rem;
            overflow: hidden;
          }
        }
      `}} />
    </div>
  )
}
