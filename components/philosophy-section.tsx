"use client"

import { useEffect, useRef, useState } from "react"

const philosophies = [
  {
    number: "01",
    title: "Silence as Feature",
    description:
      "No notifications by default. No badges. No red dots. The system assumes you're doing important work and protects that assumption.",
  },
  {
    number: "02",
    title: "Intentional Friction",
    description:
      "Some things should be hard to reach. Social media requires a 30-second wait. News apps only open at scheduled times you set.",
  },
  {
    number: "03",
    title: "Earned Access",
    description:
      "Complete a focus session to unlock communication apps. The system rewards deep work with connection, not the inverse.",
  },
  {
    number: "04",
    title: "Spatial Memory",
    description:
      "Your workspace remembers where you left off. Projects live in physical space you can return to, like a real studio.",
  },
]

export function PhilosophySection() {
  const [activeIndex, setActiveIndex] = useState(0)
  const sectionRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const index = Number(entry.target.getAttribute("data-index"))
            setActiveIndex(index)
          }
        })
      },
      { threshold: 0.6 },
    )

    const items = sectionRef.current?.querySelectorAll("[data-index]")
    items?.forEach((item) => observer.observe(item))

    return () => observer.disconnect()
  }, [])

  return (
    <section ref={sectionRef} className="py-32 md:py-48">
      <div className="max-w-6xl mx-auto px-6 md:px-12">
        <header className="mb-24 md:mb-32">
          <p className="text-xs tracking-[0.4em] text-muted-foreground uppercase mb-6">Philosophy</p>
          <h2 className="font-serif text-3xl md:text-5xl max-w-2xl leading-tight">
            Built on principles that protect your attention
          </h2>
        </header>

        <div className="space-y-32 md:space-y-48">
          {philosophies.map((item, index) => (
            <div
              key={item.number}
              data-index={index}
              className={`grid md:grid-cols-2 gap-8 md:gap-16 transition-opacity duration-700 ${
                activeIndex === index ? "opacity-100" : "opacity-40"
              }`}
            >
              <div className="space-y-4">
                <span className="text-xs font-mono text-accent">{item.number}</span>
                <h3 className="font-serif text-2xl md:text-4xl">{item.title}</h3>
              </div>
              <p className="text-muted-foreground text-lg leading-relaxed md:pt-8">{item.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
