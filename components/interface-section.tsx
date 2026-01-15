"use client"

import { useState } from "react"

export function InterfaceSection() {
  const [focusMode, setFocusMode] = useState(false)
  const [currentTime] = useState("14:32")

  return (
    <section className="py-32 md:py-48">
      <div className="max-w-6xl mx-auto px-6 md:px-12">
        <header className="mb-16 md:mb-24">
          <p className="text-xs tracking-[0.4em] text-muted-foreground uppercase mb-6">Interface</p>
          <h2 className="font-serif text-3xl md:text-5xl max-w-2xl leading-tight">
            Everything you need, nothing you don't
          </h2>
        </header>

        {/* Interactive demo */}
        <div className="bg-card rounded-2xl border border-border overflow-hidden">
          {/* Top bar */}
          <div className="flex items-center justify-between px-6 py-4 border-b border-border">
            <div className="flex items-center gap-6">
              <span className="font-mono text-sm text-muted-foreground">{currentTime}</span>
              <span className="text-xs tracking-wide text-muted-foreground">
                {focusMode ? "Deep Focus Active" : "Open Mode"}
              </span>
            </div>
            <button
              onClick={() => setFocusMode(!focusMode)}
              className={`px-4 py-2 text-xs tracking-wide rounded-full transition-all ${
                focusMode
                  ? "bg-accent text-accent-foreground"
                  : "bg-secondary text-muted-foreground hover:text-foreground"
              }`}
            >
              {focusMode ? "Exit Focus" : "Enter Focus"}
            </button>
          </div>

          {/* Main interface */}
          <div className="p-8 md:p-12 min-h-[400px] relative">{focusMode ? <FocusInterface /> : <OpenInterface />}</div>
        </div>

        <p className="text-center text-muted-foreground text-sm mt-8">
          Toggle between modes to see how Artist OS adapts to your intent
        </p>
      </div>
    </section>
  )
}

function OpenInterface() {
  return (
    <div className="grid md:grid-cols-3 gap-6 animate-in fade-in duration-500">
      {/* Projects */}
      <div className="space-y-4">
        <h4 className="text-xs tracking-[0.2em] text-muted-foreground uppercase">Recent Projects</h4>
        <div className="space-y-2">
          {["Album Artwork", "Client Pitch", "Personal Essay"].map((project) => (
            <div
              key={project}
              className="p-4 bg-secondary rounded-lg hover:bg-secondary/80 transition-colors cursor-pointer"
            >
              <span className="text-sm">{project}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Today */}
      <div className="space-y-4">
        <h4 className="text-xs tracking-[0.2em] text-muted-foreground uppercase">Today</h4>
        <div className="space-y-3 text-sm text-muted-foreground">
          <div className="flex justify-between">
            <span>Focus time</span>
            <span className="font-mono">3h 24m</span>
          </div>
          <div className="flex justify-between">
            <span>Sessions completed</span>
            <span className="font-mono">4</span>
          </div>
          <div className="flex justify-between">
            <span>Messages (batched)</span>
            <span className="font-mono">12</span>
          </div>
        </div>
      </div>

      {/* Quick access */}
      <div className="space-y-4">
        <h4 className="text-xs tracking-[0.2em] text-muted-foreground uppercase">Tools</h4>
        <div className="grid grid-cols-2 gap-2">
          {["Canvas", "Write", "Voice", "Calendar"].map((tool) => (
            <div
              key={tool}
              className="p-4 bg-secondary rounded-lg text-center text-sm hover:bg-secondary/80 transition-colors cursor-pointer"
            >
              {tool}
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

function FocusInterface() {
  return (
    <div className="flex flex-col items-center justify-center h-full min-h-[300px] animate-in fade-in duration-500">
      <div className="text-center space-y-8 max-w-lg">
        <div className="space-y-2">
          <p className="text-xs tracking-[0.3em] text-accent uppercase">Current Project</p>
          <h3 className="font-serif text-3xl">Album Artwork</h3>
        </div>

        <div className="w-full h-px bg-border" />

        <p className="text-muted-foreground leading-relaxed">
          All notifications silenced. Messages will be batched and delivered when you exit focus mode.
        </p>

        <div className="font-mono text-4xl text-accent">47:23</div>
        <p className="text-xs text-muted-foreground">Time in focus</p>
      </div>
    </div>
  )
}
