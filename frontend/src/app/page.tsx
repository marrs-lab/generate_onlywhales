
/* <p className="mt-[65vh] md:mt-[55vh] inline-block max-w-xl text-left text-white/95 text-[clamp(0.75rem,2vw,1.5rem)] drop-shadow-xl [-webkit-text-stroke:.5px_rgba(0,0,0,.9)] [text-shadow:0_1px_0_rgba(0,0,0,.5)] [text-shadow:0_3px_12px_rgba(0,0,0,.75)]">
                        {s.accent}
                    </p> */

//Which lines should I refactor given the code, and why is it glaringly problematic? What about it needs to be refactored?
//Sanity check-- are the variables easily readable and understandable?

"use client";

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { useEffect, useState } from "react";

const IMAGES = [
    { id: "/hero/hero1.jpg", title: "Create Comm-Ocean", accent: "Wherever, whenever." },
    { id: "/hero/hero2.jpg", title: "Sand-sational Sensing", accent: "Species-aware and tailor built for you." },
    { id: "/hero/hero3.jpg", title: "Fin-tastic Finds", accent: "Let's keep you in the ecoLoop." },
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
    className="fixed inset-0 overflow-hidden bg-center bg-cover bg-no-repeat"
    style={{ backgroundImage: `url(${s.id})` }}
    >
    <div className="absolute inset-x-0 top-0 z-30">
        <NavLinkBar />
    </div>

    <img src="/hero/overlay.png" 
    className="absolute inset-0 z-10 h-full w-full object-cover" />

    <div className="relative z-20 flex h-full items-start justify-center px-8 pt-16 md:px-16">
        <section className="w-full max-w-5xl text-center">
        <h1 className="text-white drop-shadow-xl">
            <span className="logo-hand font-bold whitespace-nowrap text-[clamp(3rem,6vw,8rem)]">
                {s.title}
            </span>
        </h1>

        <div className="mt-85">
            <LinkButton href="/tool" variant={LinkButtonVariant.HIGHLIGHT}>
                Get started now!
            </LinkButton>
            </div>
        </section>
    </div>

        <div className="pointer-events-none absolute inset-0 bg-black/5" />
    </main>
    );
}
