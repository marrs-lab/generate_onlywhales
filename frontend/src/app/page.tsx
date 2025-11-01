//Which lines should I refactor given the code, and why is it glaringly problematic? What about it needs to be refactored?
//Which lines are unnecessary?
//Do not change the syntax, logic, or anything else about the code. However, help me keep as consistent of style as possible.
//Sanity check-- are the variables easily readable and understandable?
//Help me figure out why the cutout layer isn't properly color-matching the background colors of the Page Sections.

"use client";

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import ContactSection from "@/components/organisms/PageSections/ContactSection";
import HelpSection from "@/components/organisms/PageSections/HelpSection";
import { useEffect, useState } from "react";

const IMAGES = [
    { id: "/hero/hero1.jpg", title: "", accent: "Wherever, whenever."},
    { id: "/hero/hero2.jpg", title: "", accent: "Species-aware and tailor built for you."},
    { id: "/hero/hero3.jpg", title: "", accent: "Let's keep you in the ecoLoop."},
    { id: "/hero/hero4.jpg", title: "", accent: "placeholder"},
];

const INTERVAL = 10_000;


export default function Home() {
    const [slide, setSlide] = useState(0);
    useEffect(() => {
    const t = setInterval(() => setSlide((i) => (i + 1) % IMAGES.length), INTERVAL);
    return () => clearInterval(t);
}, []);

const s = IMAGES[slide];


return (
    <main className="relative w-full bg-[var(--color-secondary)]">
        <div className="fixed inset-x-0 top-0 z-50">
            <NavLinkBar />
        </div>

        <section id="splash"
            className="relative h-[100dvh] overflow-hidden">
            <div className="absolute inset-0 z-0">
                {IMAGES.map((x, i) => (
                    <img key={x.id}
                        src={x.id}
                        className={`slider ${i === slide ? "current-active" : ""}`}/>
                ))}
            </div>

            <div className="relative z-20 flex h-full items-start justify-center px-8 pt-24 md:px-16">
                <section className="w-full max-w-5xl text-center">
                    <h1 className="splash-text">
                        {s.title}
                    </h1>
                </section>
            </div>

            <div className="cutout" />

            <div className="relative z-30 mt-8 inline-block">
                <LinkButton href="/tool"
                    variant={LinkButtonVariant.HIGHLIGHT}
                    className="px-8 py-4 text-lg md:text-xl font-bold shadow-lg">
                        Get Started HERE!
                    </LinkButton>
                </div>
            </section>

        <section className="bg-[var(--color-secondary)] -mt-px">
            <HelpSection />
        </section>
        <section className="bg-[var(--color-secondary)]">
            <ContactSection />
        </section>
    </main>
    );
}

//button should have gesture push framer
//words should fly out and in