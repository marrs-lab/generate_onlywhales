"use client";

import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import Link from "next/link";

export default function ToolLanding() {
    return (
        <main
            className="relative min-h-screen w-full bg-gradient-to-br
            from-[var(--ocean-start)]
            via-[var(--color-primary)]
            to-[var(--ocean-end)]
            text-[rgba(var(--color-secondary-rgb))]"
        >
            <NavLinkBar />

            <div className="container mx-auto grid place-items-center px-6">
                <section className="w-full max-w-5xl">
                    <header className="mb-10 text-center">
                        <h1 className="splash-text !text-[50px] mx-auto">
                            What would you like to do today?
                        </h1>
                    </header>

                    <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
                        <Link
                            href="/tool"
                            className="bg-white/10 backdrop-blur-md rounded-2xl p-8 md:p-12 border border-white/20 shadow-2xl"
                        >
                            <div className="mb-4 flex items-center gap-3">
                                <div className="grid h-10 w-10 place-items-center rounded-full border border-white/20 bg-white/10 text-lg">
                                    🐋
                                </div>
                                <h2 className="text-white text-lg font-semibold">
                                    Generate Images!
                                </h2>
                            </div>

                            <p className="mb-5 text-sm text-white/80">
                                Create realistic whale images in various contexts with context-aware
                                tags.
                            </p>
                        </Link>

                        <Link
                            href="/tool/upload"
                            className="bg-white/10 backdrop-blur-md rounded-2xl p-8 md:p-12 border border-white/20 shadow-2xl"
                        >
                            <div className="mb-4 flex items-center gap-3">
                                <div className="grid h-10 w-10 place-items-center rounded-full border border-white/20 bg-white/10 text-lg">
                                    ☁️
                                </div>
                                <h2 className="text-white text-lg font-semibold">
                                    Upload Your Own!
                                </h2>
                            </div>

                            <p className="mb-5 text-sm text-white/80">
                                Upload and tag your own images to our growing database.
                            </p>
                        </Link>
                    </div>
                </section>
            </div>

            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
