import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import { MenuButton } from "@/components/molecules/MenuButton";

interface NavLink {
    href: string;
    label: string;
}

interface NavLinksProps {
    mobile?: boolean;
    showMenu?: boolean;
    showTitle?: boolean;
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
    showMenu = false,
    showTitle = true,
    showHomeLink = false,
}) => {
    const containerClasses = mobile
        ? "flex flex-col space-y-4"
        : "hidden md:flex items-center justify-end space-x-4";

    const links = NAV_LINKS.filter((link) => (showHomeLink ? true : link.label !== "Home"));

    return (
        <nav
            className="relative z-20 flex items-center justify-between border-b border-white/10 bg-slate-900/60 px-4 py-3 backdrop-blur md:px-6"
            role="navigation"
            aria-label="Main navigation"
        >
            <div className="flex-shrink-0 w-9">{showMenu && <MenuButton />}</div>
            {showTitle && <header className="text-lg font-semibold text-white">Ecoloop AI</header>}
            <div className={containerClasses}>
                {links.map((link) => (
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
