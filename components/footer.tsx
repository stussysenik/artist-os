"use client"

import type React from "react"

import { useState } from "react"

export function Footer() {
  const [email, setEmail] = useState("")
  const [submitted, setSubmitted] = useState(false)

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (email) {
      setSubmitted(true)
    }
  }

  return (
    <footer className="py-32 md:py-48">
      <div className="max-w-6xl mx-auto px-6 md:px-12">
        <div className="max-w-2xl mx-auto text-center space-y-12">
          <div className="space-y-6">
            <h2 className="font-serif text-4xl md:text-6xl leading-tight">Join the waitlist</h2>
            <p className="text-muted-foreground text-lg leading-relaxed">
              Artist OS is in development. We're building something different—slowly, intentionally, with the community.
              No spam. One update per month.
            </p>
          </div>

          {submitted ? (
            <div className="py-8 space-y-2">
              <p className="text-accent font-serif text-xl">You're on the list.</p>
              <p className="text-muted-foreground text-sm">We'll be in touch when there's something to share.</p>
            </div>
          ) : (
            <form onSubmit={handleSubmit} className="flex flex-col sm:flex-row gap-4 max-w-md mx-auto">
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="your@email.com"
                className="flex-1 px-6 py-4 bg-secondary border border-border rounded-lg text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-1 focus:ring-accent"
                required
              />
              <button
                type="submit"
                className="px-8 py-4 bg-foreground text-background rounded-lg text-sm tracking-wide hover:bg-foreground/90 transition-colors"
              >
                Join
              </button>
            </form>
          )}
        </div>

        {/* Bottom */}
        <div className="mt-32 pt-8 border-t border-border flex flex-col md:flex-row justify-between items-center gap-6 text-sm text-muted-foreground">
          <div className="flex items-center gap-2">
            <span className="tracking-[0.2em] uppercase text-xs">Artist OS</span>
            <span className="opacity-50">·</span>
            <span className="opacity-50">Tools that disappear</span>
          </div>
          <div className="flex gap-8">
            <span className="hover:text-foreground transition-colors cursor-pointer">Manifesto</span>
            <span className="hover:text-foreground transition-colors cursor-pointer">Updates</span>
            <span className="hover:text-foreground transition-colors cursor-pointer">Contact</span>
          </div>
        </div>
      </div>
    </footer>
  )
}
