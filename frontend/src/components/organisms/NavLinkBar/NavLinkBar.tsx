"use client"

import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { usePathname } from "next/navigation";

interface NavLink {
    href: string;
    label: string;
}

interface NavLinksProps {
    mobile?: boolean;
    path?: string;
    showMenu?: boolean;
    showHomeLink?: boolean;
    //add config to toggle each of nav links?
}

const NAV_LINKS: NavLink[] = [
    { href: "/tool", label: "Tool" },
    { href: "/about", label: "About" },
    { href: "/contact", label: "Contact" },
    { href: "/", label: "Home" },
];

export const NavLinkBar: React.FC<NavLinksProps> = ({
    mobile = false,
    path,
    showMenu = false,
    showHomeLink,
}) => {
    const pathway = usePathname() || "/";
    const pathfinder = path && path.length > 0 ? path: pathway;
    const active = (href:string) => pathfinder === href || (pathfinder.startsWith(href + "/"));
    const activeLinks = NAV_LINKS.filter((link => !active(link.href)))
    const containerClasses = mobile
        ? "flex flex-col space-y-4"
        : "hidden md:flex items-center justify-end space-x-4";

    return (
        <nav
            className="relative z-20 flex items-center justify-end px-4 py-3 backdrop-blur md:px-5"
            role="navigation"
            aria-label="Main navigation"
        >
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
    );
};
