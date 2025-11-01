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

        <section className="relative">
            <MissionSection />
        </section>
    </main>
    );
}

//button should have gesture push framer