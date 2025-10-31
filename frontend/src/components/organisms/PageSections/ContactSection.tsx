import { ContactFormHero } from "@/components/atoms/ContactFormHero";
import { ContactForm } from "@/components/molecules/ContactForm";

export default function Contact() {
    return (
        <main className="relative w-full bg-[var(--color-secondary)] text-[var(--color-text)]">

            <div className="container mx-auto px-6 py-16">
                <div className="max-w-4xl mx-auto">
                    <ContactFormHero />

                    <div className="bg-white/10 backdrop-blur-md rounded-2xl p-8 md:p-12 border border-white/20 shadow-2xl">
                        <ContactForm className="max-w-2xl mx-auto" />
                    </div>
                </div>
            </div>
        </main>
    );
}
