"use client"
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
    offscreen: {opacity: 0, transition: {
        duration: 0.5,
        ease: "easeOut"},
    },
    onscreen: {opacity: 1, transition: {
        duration: 0.5,
        ease: "easeOut"},
    },
}

const NAV_LINKS: NavLink[] = [
    { href: "/", label: "Home" },
    { href: "/#helpsection", label: "Guide" },
    { href: "/#missionsection", label: "Mission" },
    { href: "/contact", label: "Contact" },
    { href: "/tool/landing", label: "Tool" },
];


export const NavLinkBar: React.FC<NavLinksProps> = ({
    mobile = false,
}) => {
    const activeLinks = NAV_LINKS
    const pathname = usePathname();
    const toolPage = pathname?.startsWith("/tool") ?? false;
    const fixedBar = "fixed inset-x-0 top-0 z-[125] grid grid-cols-[2rem_1fr_auto]" +
    "px-4 py-3 md:px-6";
    const containerClasses = mobile
        ? "flex flex-col space-y-4"
        : "hidden md:flex items-center justify-end space-x-4";
    
    const { scrollYProgress } = useScroll();
    const [fadeState, setState] = React.useState < "onscreen" | "offscreen" > ("onscreen");
    useMotionValueEvent(scrollYProgress, "change", (i) => {
        if (toolPage) return; 
        setState(i > 0.025 ? "offscreen" : "onscreen");
    });

    return (
        <motion.nav variants={FadeVariant} animate={fadeState}>
            <Link href="/" className = "flex px-2 pt-2 md:px-6">
                <Image
                    src="/misc-icons/logo.png"
                    alt="write later"
                    width={180}
                    height={90} />
            </Link>
        <nav
            className={fixedBar}
            role="navigation"
            aria-label="Main navigation">

            <div className={containerClasses}>
                {activeLinks.map((link) => (
                    <LinkButton
                        key={link.href}
                        href={link.href}
                        variant={LinkButtonVariant.NAV_BAR}
                    >
                        {link.label}
                    </LinkButton>
                ))}
            </div>
        </nav>
        </motion.nav>
    );
};