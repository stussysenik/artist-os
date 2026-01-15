"use client"

import { useEffect, useState } from "react"

export function HeroSection() {
  const [time, setTime] = useState("")
  const [mounted, setMounted] = useState(false)

  useEffect(() => {
    setMounted(true)
    const updateTime = () => {
      const now = new Date()
      setTime(
        now.toLocaleTimeString("en-US", {
          hour: "2-digit",
          minute: "2-digit",
          hour12: false,
        }),
      )
    }
    updateTime()
    const interval = setInterval(updateTime, 1000)
    return () => clearInterval(interval)
  }, [])

  return (
    <section className="relative h-screen flex flex-col justify-between p-6 md:p-12 overflow-hidden">
      {/* Minimal header */}
      <header className="flex justify-between items-start">
        <div className="space-y-1">
          <p className="text-xs tracking-[0.3em] text-muted-foreground uppercase">Artist OS</p>
          <p className="text-xs text-muted-foreground font-mono">{mounted ? time : "00:00"}</p>
        </div>
        <nav className="text-xs tracking-[0.2em] text-muted-foreground uppercase">
          <span className="opacity-50">v0.1</span>
        </nav>
      </header>

      {/* Central statement */}
      <div className="flex-1 flex items-center justify-center">
        <div className="max-w-4xl text-center space-y-8">
          <p className="text-xs tracking-[0.4em] text-muted-foreground uppercase mb-8">Tools That Disappear</p>
          <h1 className="font-serif text-5xl md:text-7xl lg:text-8xl leading-[0.9] tracking-tight text-balance">
            Technology in service
            <br />
            <span className="text-accent">of the work</span>
          </h1>
          <p className="text-muted-foreground text-lg md:text-xl max-w-xl mx-auto leading-relaxed mt-12">
            An operating system reimagined from kernel-level for artists, writers, designers, and makers who value deep
            focus over constant connection.
          </p>
        </div>
      </div>

      {/* Scroll indicator */}
      <footer className="flex justify-center">
        <div className="flex flex-col items-center gap-4 text-muted-foreground">
          <span className="text-xs tracking-[0.3em] uppercase">Scroll to explore</span>
          <div className="w-px h-12 bg-border relative overflow-hidden">
            <div
              className="absolute inset-x-0 h-4 bg-accent/50 animate-pulse"
              style={{ animation: "slideDown 2s ease-in-out infinite" }}
            />
          </div>
        </div>
      </footer>

      <style jsx>{`
        @keyframes slideDown {
          0%, 100% { transform: translateY(-100%); }
          50% { transform: translateY(300%); }
        }
      `}</style>
    </section>
  )
}
