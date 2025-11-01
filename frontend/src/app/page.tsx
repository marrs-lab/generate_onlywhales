//Which lines should I refactor given the code, and why is it glaringly problematic? What about it needs to be refactored?
//Which lines are unnecessary?
//Do not change the syntax, logic, or anything else about the code. However, help me keep as consistent of style as possible.
//Sanity check-- are the variables easily readable and understandable?
//Help me figure out why the cutout layer isn't properly color-matching the background colors of the Page Sections.

"use client";

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import HelpSection from "@/components/organisms/PageSections/HelpSection";
import MissionSection from "@/components/organisms/PageSections/MissionSection";
import { motion, useMotionValueEvent, useScroll, type Variants } from "framer-motion";
import * as React from "react";

const FadeVariant: Variants = {
    offscreen: {opacity: 0, transition: {
        duration: 0.4,
        ease: "easeOut"},
    },
    onscreen: {opacity: 1, transition: {
        duration: 0.4,
        ease: "easeOut"},
    },
}

export default function Home() {
    const { scrollYProgress } = useScroll();
    const [fadeState, setState] = React.useState < "onscreen" | "offscreen" > ("onscreen");
    useMotionValueEvent(scrollYProgress, "change", (i) => {
        setState(i > 0.025 ? "offscreen" : "onscreen");
    });

return (
    <main className="relative w-full bg-[var(--color-secondary)]">
        <div className="fixed inset-x-0 top-0 z-40">
            <NavLinkBar />
        </div>

        <section id="splash"
            className="relative h-[100dvh] overflow-hidden">
                <div className="absolute inset-0 z-0" style= {{backgroundImage: "url(/hero/hero3.jpg)", backgroundSize: "cover"}} />

                <video className= "absolute inset-0 z-0 h-full w-full object-cover"
                    playsInline autoPlay loop muted>
                    <source src="/hero/landing.webm" type="video/webm" />
                    <source src="/hero/landing.mp4" type="video/mp4"/>
                </video>

            <motion.div variants={FadeVariant} animate={fadeState}>
                <div className="absolute inset-x-0 bottom-33 flex items-center justify-end md:pr-17 z-45">
                    <section className="w-full max-w-5xl flex items-center justify-end">
                        <h1 className="splash-text !text-transparent bg-clip-text bg-gradient-to-r from-[var(--color-muted)] to-[var(--color-primary)]"> 
                            ecoLoop 
                        </h1>
                    </section>
                </div>

                <div className="absolute inset-x-0 bottom-26 justify-items-end md:pr-33 z-45">
                    <section className="w-full max-w-5xl flex items-center justify-end">
                        <h2 className="accent-text !text-[var(--color-text)]"> 
                            Whalewatching reimagined. 
                        </h2>
                    </section>
                </div>
            </motion.div>

            <motion.div variants={FadeVariant} 
                animate={fadeState} 
                whileHover={{ scale: 1.025, transition: { duration: 0.3 } }}
                className="absolute inset-x-0 bottom-5 grid items-center justify-items-end pr-5 md:pr-5 z-50">
                <LinkButton href="/tool"
                    variant={LinkButtonVariant.HIGHLIGHT}
                    className="pointer-events-auto px-40 py-5 !bg-[var(--color-primary)] text-white">
                        Click here to get started!
                </LinkButton>
            </motion.div>

            <div className="cutout absolute inset-x-0 z-30 pointer-events-none" />
        </section>

        <section id="helpsection" className="bg-[var(--color-secondary)] -mt-px">
            <HelpSection />
        </section>

        <section id="missionsection" className="relative">
            <MissionSection />
        </section>
    </main>
    );
}