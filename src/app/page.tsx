import Link from "next/link";

const NAV_LINKS = [
    { href: "/tool", label: "Tool" },
    { href: "/about", label: "About" },
    { href: "/contact", label: "Contact" },
] satisfies { href: string; label: string }[];

const navLinkClasses =
    "inline-flex items-center rounded-full border border-white/25 bg-white/15 px-4 py-2 text-sm font-semibold text-white shadow-sm backdrop-blur transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/80 hover:border-white/40 hover:bg-white/25 md:text-base";

export default function Home() {
    return (
        <main
            className="relative min-h-screen w-full bg-right-top bg-cover bg-no-repeat"
            style={{ backgroundImage: "url(/landing-hero.png)" }}
        >
            <nav aria-label="Primary" className="fixed right-6 top-6 z-50 flex items-center gap-3">
                {NAV_LINKS.map(({ href, label }) => (
                    <Link key={href} href={href} className={navLinkClasses}>
                        {label}
                    </Link>
                ))}
            </nav>

            <div className="relative z-10 flex min-h-screen items-center justify-start px-8 md:px-16">
                <section className="max-w-xl text-center md:text-left">
                    <h1 className="leading-none text-white drop-shadow-md">
                        <span className="logo-hand align-baseline text-7xl font-bold md:text-8xl">
                            Ecoloop AI
                        </span>
                    </h1>

                    <p className="mt-5 text-white/85">Explore all our data and options</p>

                    <div className="mt-8">
                        <Link
                            href="/tool"
                            className="inline-flex items-center justify-center rounded-full bg-[#BFC9D1] px-6 py-3 text-sm font-semibold text-slate-900/90 shadow-sm transition hover:brightness-110 active:translate-y-px md:text-base"
                        >
                            Get started
                        </Link>
                    </div>
                </section>
            </div>

            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
