//Which lines should I refactor given the code, and why is it glaringly problematic? What about it needs to be refactored?
//Sanity check-- are the variables easily readable and understandable?

"use client";

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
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
    <main
    className="fixed inset-0 overflow-hidden bg-center bg-cover bg-no-repeat">
    <div className="absolute inset-0 z-10">
        {IMAGES.map((x, i) => (
            <img key = {x.id}
            src = {x.id}
            className={`slider ${i === slide ? "current-active" : ""}`}
            />
        ))} 
    </div>

    <div className="absolute inset-x-0 top-0 z-50">
        <NavLinkBar />
    </div>

    <div className="relative z-20 flex h-full items-start justify-center px-8 pt-16 md:px-16">
        <section className="w-full max-w-5xl text-center">
        <h1 className="hero-splash-text">
                {s.title}
        </h1>

        <div className= "cutout"/>

        <div className="relative z-30 mt-8 inline-block">
            <LinkButton href="/tool" 
                variant={LinkButtonVariant.HIGHLIGHT}
                className= "px-8 py-4 text-lg md:text-xl font-bold shadow-lg">
                    Get Started HERE!
                </LinkButton>
            </div>
        </section>
    </div>

        <div className="pointer-events-none absolute inset-0 bg-black/5" />
    </main>
    );
}
