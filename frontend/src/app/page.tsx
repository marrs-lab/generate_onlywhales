//Which lines should I refactor given the code, and why is it glaringly problematic? What about it needs to be refactored?
//Which lines are unnecessary?
//Do not change the syntax, logic, or anything else about the code. However, help me keep as consistent of style as possible.
//Sanity check-- are the variables easily readable and understandable?
//Help me figure out why the cutout layer isn't properly color-matching the background colors of the Page Sections.

/*<div className= "pointer-events-none absolute inset-0 grid z-100">
                <span className= "accent-text !text-[var(--color-text)] !text-[25px]">
                    Click here to get started!
                </span>
            </div> */

"use client";

import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import HelpSection from "@/components/organisms/PageSections/HelpSection";
import MissionSection from "@/components/organisms/PageSections/MissionSection";
import Link from "next/link";

export default function Home() {
return (
    <main className="relative w-full bg-[var(--color-secondary)]">
        <div className="fixed inset-x-0 top-0 z-50">
            <NavLinkBar />
        </div>

        <section id="splash"
            className="relative h-[100dvh] overflow-hidden">
                <div className="absolute inset-0 z-0" style= {{backgroundImage: "url(/hero/hero1.jpg)", backgroundSize: "cover"}} />

                <video className= "absolute inset-0 z-0 h-full w-full object-cover"
                    playsInline autoPlay loop muted>
                    <source src="/hero/placeholder.webm" type="video/webm" />
                    <source src="/hero/placeholder.mp4" type="video/mp4"/>
                </video>

            <div className="relative z-20 flex h-full items-start justify-center px-8 pt-24 md:px-16">
                <section className="w-full max-w-5xl text-center">
                    <h1 className="splash-text"> Placeholder </h1>
                </section>
            </div>

            <Link href="/tool" className="cutout cursor-pointer block z-50"/>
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

//TODO button should have gesture push framer motion on hover