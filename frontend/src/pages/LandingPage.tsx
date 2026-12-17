import { HeroSection } from "../components/common/HeroSection"
import { FeaturesGrid } from "../components/common/FeaturesGrid"
import { CTAButton } from "../components/common/CTAButton"

export default function LandingPage() {
  return (
    <section className="min-h-screen bg-gray-50">
      <HeroSection />
      <FeaturesGrid />
      <CTAButton />
    </section>
  )
}