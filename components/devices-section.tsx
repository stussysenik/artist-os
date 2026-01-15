"use client"

import { useState } from "react"

const devices = [
  {
    id: "phone",
    name: "Pocket",
    subtitle: "E-ink companion",
    description:
      'A 4.7" e-ink device. No color screen. No infinite scroll. Voice notes, calendar, focused messages. Battery lasts two weeks.',
    specs: ["E-ink display", "7-day battery", "Voice-first", "LTE optional"],
  },
  {
    id: "tablet",
    name: "Canvas",
    subtitle: "Thinking surface",
    description:
      '10.3" e-ink tablet for sketching, writing, reading. Paper-like texture. No apps—just tools. Syncs silently with your studio.',
    specs: ["Paper texture", "Pressure sensitive", "No notifications", "Infinite canvas"],
  },
  {
    id: "desktop",
    name: "Studio",
    subtitle: "Creative workstation",
    description:
      "Full-power desktop environment. Single-window focus mode. Automatic project switching based on time of day. AI that assists, never interrupts.",
    specs: ["M-series native", "Focus modes", "Project spaces", "Local AI"],
  },
]

export function DevicesSection() {
  const [activeDevice, setActiveDevice] = useState("desktop")
  const device = devices.find((d) => d.id === activeDevice)!

  return (
    <section className="py-32 md:py-48 bg-card">
      <div className="max-w-6xl mx-auto px-6 md:px-12">
        <header className="mb-16 md:mb-24">
          <p className="text-xs tracking-[0.4em] text-muted-foreground uppercase mb-6">Ecosystem</p>
          <h2 className="font-serif text-3xl md:text-5xl max-w-2xl leading-tight">Three surfaces, one philosophy</h2>
        </header>

        {/* Device selector */}
        <div className="flex gap-1 mb-16 p-1 bg-secondary rounded-lg w-fit">
          {devices.map((d) => (
            <button
              key={d.id}
              onClick={() => setActiveDevice(d.id)}
              className={`px-6 py-3 text-sm tracking-wide transition-all rounded-md ${
                activeDevice === d.id ? "bg-background text-foreground" : "text-muted-foreground hover:text-foreground"
              }`}
            >
              {d.name}
            </button>
          ))}
        </div>

        {/* Device display */}
        <div className="grid lg:grid-cols-2 gap-16 items-center">
          <div className="order-2 lg:order-1 space-y-8">
            <div>
              <p className="text-xs tracking-[0.3em] text-accent uppercase mb-3">{device.subtitle}</p>
              <h3 className="font-serif text-4xl md:text-5xl mb-6">{device.name}</h3>
              <p className="text-muted-foreground text-lg leading-relaxed">{device.description}</p>
            </div>
            <div className="flex flex-wrap gap-3">
              {device.specs.map((spec) => (
                <span
                  key={spec}
                  className="px-4 py-2 text-xs tracking-wide border border-border rounded-full text-muted-foreground"
                >
                  {spec}
                </span>
              ))}
            </div>
          </div>

          <div className="order-1 lg:order-2 flex justify-center">
            <DeviceMockup type={activeDevice} />
          </div>
        </div>
      </div>
    </section>
  )
}

function DeviceMockup({ type }: { type: string }) {
  if (type === "phone") {
    return (
      <div className="w-48 h-96 bg-[#1a1a1a] rounded-3xl p-3 shadow-2xl border border-border/50">
        <div className="w-full h-full bg-[#f5f3ef] rounded-2xl flex flex-col p-4 font-mono text-[#1a1a1a]">
          <div className="text-xs text-center opacity-50 mb-6">09:41</div>
          <div className="flex-1 space-y-4">
            <div className="text-center space-y-1">
              <p className="text-2xl font-serif">Wednesday</p>
              <p className="text-xs opacity-50">January 15</p>
            </div>
            <div className="border-t border-[#1a1a1a]/10 pt-4 space-y-3">
              <div className="text-xs opacity-50">TODAY</div>
              <div className="text-sm">10:00 — Studio session</div>
              <div className="text-sm">14:00 — Review with Sarah</div>
            </div>
          </div>
          <div className="text-xs text-center opacity-30">Hold to record</div>
        </div>
      </div>
    )
  }

  if (type === "tablet") {
    return (
      <div className="w-80 h-[420px] bg-[#1a1a1a] rounded-2xl p-2 shadow-2xl border border-border/50">
        <div className="w-full h-full bg-[#f5f3ef] rounded-xl flex flex-col">
          <div className="flex-1 p-6 space-y-4">
            <div className="w-3/4 h-2 bg-[#1a1a1a]/10 rounded" />
            <div className="w-1/2 h-2 bg-[#1a1a1a]/10 rounded" />
            <div className="w-2/3 h-2 bg-[#1a1a1a]/10 rounded" />
            <div className="mt-8 border border-[#1a1a1a]/20 rounded-lg h-32 flex items-center justify-center">
              <svg className="w-8 h-8 text-[#1a1a1a]/20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={1}
                  d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z"
                />
              </svg>
            </div>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="w-full max-w-md h-64 bg-[#1a1a1a] rounded-lg p-2 shadow-2xl border border-border/50">
      <div className="w-full h-full bg-[#0a0a0a] rounded flex">
        {/* Sidebar */}
        <div className="w-16 border-r border-border/30 p-2 space-y-3">
          <div className="w-4 h-4 rounded bg-accent/30 mx-auto" />
          <div className="w-4 h-4 rounded bg-border mx-auto" />
          <div className="w-4 h-4 rounded bg-border mx-auto" />
        </div>
        {/* Main area */}
        <div className="flex-1 p-4 space-y-3">
          <div className="text-xs text-muted-foreground font-mono">Project: Album Artwork</div>
          <div className="h-24 border border-border/30 rounded flex items-center justify-center">
            <span className="text-muted-foreground text-xs">Canvas</span>
          </div>
          <div className="flex gap-2">
            <div className="h-6 w-16 bg-secondary rounded text-xs flex items-center justify-center text-muted-foreground">
              Layers
            </div>
            <div className="h-6 w-16 bg-secondary rounded text-xs flex items-center justify-center text-muted-foreground">
              Export
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
