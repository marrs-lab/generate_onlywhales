//Without changing my code's syntax, logic, structure, and so on (or adding/deleting sections), please clean the styling of the code for consistency.

"use client";
import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { motion, useMotionValueEvent, useScroll, type Variants } from "framer-motion";
import Image from "next/image";
import Link from "next/link";
import { usePathname } from "next/navigation";
import * as React from "react";

interface NavLink {
    href: string;
    label: string;
}

interface NavLinksProps {
    mobile?: boolean;
}

const FadeVariant: Variants = {
    offscreen: {
        opacity: 0,
        transition: {
            duration: 0.5,
            ease: "easeOut",
        },
    },
    onscreen: {
        opacity: 1,
        transition: {
            duration: 0.5,
            ease: "easeOut",
        },
    },
};

//change back to /tool/landing after demo
const NAV_LINKS: NavLink[] = [
    { href: "/", label: "Home" },
    { href: "/#helpsection", label: "Guide" },
    { href: "/#missionsection", label: "Mission" },
    { href: "/contact", label: "Contact" },
    { href: "/tool/landing", label: "Tool" },
];

export const NavLinkBar: React.FC<NavLinksProps> = ({ mobile = false }) => {
    const activeLinks = NAV_LINKS;
    const pathname = usePathname();
    const toolPage = pathname?.startsWith("/tool") ?? false;
    const fixedBar =
        "fixed inset-x-0 top-0 z-[125] grid grid-cols-[2rem_1fr_auto]" + "px-4 py-3 md:px-6";
    const containerClasses = mobile
        ? "flex flex-col space-y-4"
        : "hidden md:flex items-center justify-end space-x-4";

    const { scrollY, scrollYProgress } = useScroll();
    const [fadeState, setState] = React.useState<"onscreen" | "offscreen">("onscreen");
    const refY = React.useRef(0);
    useMotionValueEvent(scrollY, "change", (i) => {
        if (toolPage) return;
        const setter = i - refY.current;
        refY.current = i;
        if (setter > 5 && fadeState !== "offscreen") setState("offscreen");
        if (setter < -5 && fadeState !== "onscreen") setState("onscreen");
    });

    return (
        <motion.nav
            variants={FadeVariant}
            animate={fadeState}
            aria-label="site navigation container"
        >
            <Link href="/" className="flex px-2 pt-2 md:px-6" aria-label="go to homepage">
                <Image
                    src="/misc-icons/logo.png"
                    alt="logo for the duke marine robotics & remote sensing lab"
                    width={180}
                    height={90}
                />
            </Link>
            <nav className={fixedBar} role="navigation" aria-label="main navigation bar">
                <div className={containerClasses}>
                    {activeLinks.map((link) => (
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
                </div>
            </nav>
        </motion.nav>
    );
};
