import { UploadForm } from "@/components/molecules/UploadForm";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";

export default function UploadTool() {
    return (
        <main
            className="relative min-h-screen w-full bg-gradient-to-br
            from-[var(--ocean-start)]
            via-[var(--color-primary)]
            to-[var(--ocean-end)]
            text-[rgba(var(--color-secondary-rgb))]"
        >
            <NavLinkBar />
            <div className="mt-10 grid bg-white/10 backdrop-blur-md rounded-2xl p-8 md:p-12 border border-white/20 shadow-2xl place-items-center">
                <section className="w-full max-w-3xl rounded-2xl border border-white/15 bg-white/10 p-8 shadow-2xl backdrop-blur-md">
                    <h1 className="splash-text text-center"> Upload </h1>
                    <p className="accent-text mx-auto h-auto w-full text-center">
                        {" "}
                        WIP: Stay Tuned!{" "}
                    </p>
                    <div className="mt-8 rounded-xl border border-white/10 bg-white/5 p-12 text-white">
                        <UploadForm className="max-w-2xl mx-auto" />
                    </div>
                </section>
            </div>
            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
