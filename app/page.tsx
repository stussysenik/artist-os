import { HeroSection } from "@/components/hero-section"
import { PhilosophySection } from "@/components/philosophy-section"
import { DevicesSection } from "@/components/devices-section"
import { InterfaceSection } from "@/components/interface-section"
import { PrinciplesSection } from "@/components/principles-section"
import { Footer } from "@/components/footer"

export default function Home() {
  return (
    <main className="min-h-screen">
      <HeroSection />
      <PhilosophySection />
      <DevicesSection />
      <InterfaceSection />
      <PrinciplesSection />
      <Footer />
    </main>
  )
}
