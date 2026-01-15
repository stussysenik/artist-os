const principles = [
  {
    title: "No infinite scroll",
    description: "Content has edges. When you reach the end, you've reached the end.",
  },
  {
    title: "No algorithmic feeds",
    description: "You decide what you see. Chronological always. Curation is manual.",
  },
  {
    title: "No tracking",
    description: "Your attention patterns are yours. We don't harvest, don't sell, don't analyze.",
  },
  {
    title: "Local-first",
    description: "Your work lives on your device. Cloud is optional, encrypted, and yours.",
  },
  {
    title: "Repairable",
    description: "Open bootloader. Replace any component. This is your tool, forever.",
  },
  {
    title: "Silent by default",
    description: "No sound, no vibration, no light. You check it when you choose to.",
  },
]

export function PrinciplesSection() {
  return (
    <section className="py-32 md:py-48 bg-card">
      <div className="max-w-6xl mx-auto px-6 md:px-12">
        <header className="mb-16 md:mb-24 text-center">
          <p className="text-xs tracking-[0.4em] text-muted-foreground uppercase mb-6">Commitments</p>
          <h2 className="font-serif text-3xl md:text-5xl max-w-2xl mx-auto leading-tight">What we will never do</h2>
        </header>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-px bg-border">
          {principles.map((principle) => (
            <div key={principle.title} className="bg-card p-8 md:p-10 space-y-4">
              <h3 className="font-serif text-xl">{principle.title}</h3>
              <p className="text-muted-foreground text-sm leading-relaxed">{principle.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
