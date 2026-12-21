import { ExternalLink, MapPin, Navigation } from "lucide-react";
import { Button } from "@/components/ui/button";
import SiteLayout, { Eyebrow } from "@/components/site/SiteLayout";
import CtaBand from "@/components/site/CtaBand";
import ContactSection from "@/components/site/ContactSection";
import { useSeo } from "@/hooks/useSeo";

type ClinicLocation = {
  name: string;
  addressLines: string[];
  website: string;
  websiteLabel: string;
  mapsQuery: string;
  blurb: string;
};

const LOCATIONS: ClinicLocation[] = [
  {
    name: "EBOO Center of Las Vegas",
    addressLines: ["3110 S Durango Dr, Ste 205", "Las Vegas, Nevada 89117"],
    website: "https://www.eboocenteroflasvegas.com",
    websiteLabel: "www.eboocenteroflasvegas.com",
    mapsQuery: "3110 S Durango Dr Ste 205, Las Vegas, NV 89117",
    blurb:
      "EBO3 / EBOO sessions are performed at the EBOO Center of Las Vegas, conveniently located on South Durango Drive and serving the entire Las Vegas metro.",
  },
];

export default function Locations() {
  useSeo({
    title: "Locations — EBOO Therapy in Las Vegas | rEBOOtBlood",
    description:
      "Where to find rEBOOtBlood EBO3 / EBOO therapy: the EBOO Center of Las Vegas at 3110 S Durango Dr, Ste 205, Las Vegas, NV 89117.",
  });
  return (
    <SiteLayout>
      <section className="relative pt-36 pb-16 md:pt-44 md:pb-20">
        <div className="container">
          <div className="mx-auto max-w-2xl text-center">
            <Eyebrow>Locations</Eyebrow>
            <h1 className="mt-3 text-4xl md:text-6xl">Where to find us</h1>
            <p className="mt-5 text-muted-foreground">
              EBO3 / EBOO sessions are delivered at our treatment location below. Book a consultation
              first and our care team will confirm scheduling and everything you need to prepare.
            </p>
          </div>

          <div className="mx-auto mt-14 grid max-w-xl gap-7">
            {LOCATIONS.map((loc) => (
              <div
                key={loc.name}
                className="relative overflow-hidden rounded-2xl border border-border bg-card/60 p-8"
              >
                <span className="grid h-12 w-12 place-items-center rounded-xl border border-border bg-background/50">
                  <MapPin className="h-6 w-6 text-[color:var(--gold)]" />
                </span>
                <h2 className="mt-5 text-2xl">{loc.name}</h2>
                <p className="mt-3 text-sm leading-relaxed text-muted-foreground">{loc.blurb}</p>
                <address className="mt-5 text-sm not-italic leading-relaxed text-foreground/90">
                  {loc.addressLines.map((line) => (
                    <span key={line} className="block">
                      {line}
                    </span>
                  ))}
                </address>
                <div className="mt-6 flex flex-col gap-3 sm:flex-row">
                  <a href={loc.website} target="_blank" rel="noopener noreferrer">
                    <Button className="btn-press w-full sm:w-auto">
                      {loc.websiteLabel} <ExternalLink className="ml-1.5 h-4 w-4" />
                    </Button>
                  </a>
                  <a
                    href={`https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(loc.mapsQuery)}`}
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    <Button variant="outline" className="btn-press w-full border-border bg-background/40 sm:w-auto">
                      Get directions <Navigation className="ml-1.5 h-4 w-4" />
                    </Button>
                  </a>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      <CtaBand
        heading="Ready to book your EBO3 / EBOO session?"
        sub="Check eligibility in two minutes, or contact our team to ask about scheduling and what to expect."
      />
      <ContactSection />
    </SiteLayout>
  );
}
