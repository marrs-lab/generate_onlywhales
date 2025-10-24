import React from "react";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";

export default function Home() {
    return (
        <main
            className="relative min-h-screen w-full bg-right-top bg-cover bg-no-repeat"
            style={{ backgroundImage: "url(/landing-hero.png)" }}
        >
            <NavLinkBar />

            <div className="relative z-10 flex min-h-screen items-center justify-start px-8 md:px-16">
                <section className="max-w-xl text-center md:text-left">
                    <h1 className="leading-none text-white drop-shadow-md">
                        <span className="logo-hand align-baseline text-7xl font-bold md:text-8xl">
                            Ecoloop AI
                        </span>
                    </h1>

                    <p className="mt-5 text-white/85">Explore all our data and options</p>

                    <div className="mt-8">
                        <LinkButton href="/tool" variant={LinkButtonVariant.HIGHLIGHT}>
                            Get started
                        </LinkButton>
                    </div>
                </section>
            </div>

            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
