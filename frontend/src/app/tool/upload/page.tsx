"use client";

import { UploadForm } from "@/components/molecules/UploadForm";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { ProtectedRoute } from "@/components/ProtectedRoute";

export default function UploadTool() {
    return (
        <ProtectedRoute>
            <main
                className="relative min-h-screen bg-cover bg-no-repeat text-white"
                style={{
                    backgroundImage:
                    "linear-gradient(180deg, rgba(0, 46, 83, 0.92) 0%, rgba(0, 30, 56, 0.95) 100%), url('/hero/hero1.JPG')",
                }}
            >
                <div className="absolute inset-0 bg-slate-900/35" />
                <NavLinkBar />

                <div className="relative z-10 mx-auto mt-24 max-w-4xl rounded-3xl border border-white/20 bg-white/10 p-8 shadow-2xl backdrop-blur-xl">
                    <section className="space-y-6 text-center">
                        <h1 className="splash-text text-4xl">Upload</h1>
                        <p className="accent-text mx-auto max-w-2xl text-base text-white/80">
                        Share vetted captures to improve model diversity. We support metadata, consent tags,
                        and automated quality checks to keep the training set trustworthy.
                        </p>
                        <div className="mt-10 rounded-2xl border border-white/15 bg-white/5 p-6 text-left text-white">
                            <UploadForm className="mx-auto" />
                        </div>
                    </section>
                </div>
                <div className="pointer-events-none absolute inset-0 bg-black/10" />
            </main>
        </ProtectedRoute>
    );
}
