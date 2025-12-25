"use client";

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import * as React from "react";
import { clearAuthToken, getAuthToken } from "@/lib/auth";
import { useScroll, useMotionValueEvent, motion } from "framer-motion";

interface NavLink {
    href: string;
    label: string;
}

interface NavLinksProps {
    mobile?: boolean;
}

const NAV_LINKS: NavLink[] = [
    { href: "/", label: "Home" },
    { href: "/#helpsection", label: "Guide" },
    { href: "/#missionsection", label: "Mission" },
    { href: "/contact", label: "Contact" },
    { href: "/tool/landing", label: "Tool" },
    { href: "/tool/train", label: "Train" },
    { href: "/login", label: "Login" },
];

export const NavLinkBar: React.FC<NavLinksProps> = ({ mobile = false }) => {
    const activeLinks = NAV_LINKS;
    const pathname = usePathname();
    const [isAuthed, setIsAuthed] = React.useState(false);
    const toolPage = pathname?.startsWith("/tool");

    // Auth state management
    React.useEffect(() => {
        const syncAuth = () => setIsAuthed(!!getAuthToken());
        syncAuth();
        window.addEventListener("auth-token-changed", syncAuth);
        window.addEventListener("storage", syncAuth);
        return () => {
            window.removeEventListener("auth-token-changed", syncAuth);
            window.removeEventListener("storage", syncAuth);
        };
    }, []);

    // Scroll-based hide animation
    const { scrollY } = useScroll();
    const [fadeState, setFadeState] = React.useState<"onscreen" | "offscreen">("onscreen");
    const refY = React.useRef(0);
    useMotionValueEvent(scrollY, "change", (i) => {
        if (toolPage) return;
        const delta = i - refY.current;
        refY.current = i;
        if (delta > 5 && fadeState !== "offscreen") setFadeState("offscreen");
        if (delta < -5 && fadeState !== "onscreen") setFadeState("onscreen");
    });

    return (
        <motion.nav
            className="fixed inset-x-0 top-0 z-[125] bg-gradient-to-b from-slate-950/95 to-transparent backdrop-blur-sm"
            role="navigation"
            aria-label="main navigation bar"
            animate={fadeState}
            variants={{
                onscreen: { opacity: 1, y: 0 },
                offscreen: { opacity: 0, y: -100 },
            }}
            transition={{ duration: 0.3, ease: "easeOut" }}
        >
            <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3 md:px-6">
                <Link href="/" className="flex-shrink-0" aria-label="go to homepage">
                    <Image
                        src="/misc-icons/logo.png"
                        alt="logo for the duke marine robotics & remote sensing lab"
                        width={180}
                        height={90}
                        className="h-12 w-auto md:h-14"
                    />
                </Link>

                <div className="flex items-center gap-2 md:gap-4">
                    {activeLinks
                        .filter((link) => (link.href === "/login" ? !isAuthed : true))
                        .map((link) => (
                            <LinkButton
                                key={link.href}
                                href={link.href}
                                variant={LinkButtonVariant.NAV_BAR}
                                aria-current={pathname === link.href ? "page" : undefined}
                                aria-label={`Go to ${link.label}`}
                            >
                                {link.label}
                            </LinkButton>
                        ))}
                    {isAuthed && (
                        <button
                            type="button"
                            onClick={() => {
                                clearAuthToken();
                                setIsAuthed(false);
                            }}
                            className="rounded-full border border-white/15 bg-white/10 px-4 py-2 text-sm font-medium text-white transition hover:border-cyan-200 hover:bg-cyan-300/20"
                        >
                            Logout
                        </button>
                    )}
                </div>
            </div>
        </motion.nav>
    );
};
