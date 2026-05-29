import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Product Page SEO Report',
  description: 'Product Page SEO + LLM Optimization Report',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
