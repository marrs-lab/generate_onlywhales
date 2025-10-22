import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";

interface NavLink {
    href: string;
    label: string;
}

interface NavLinksProps {
    links: NavLink[];
    mobile?: boolean;
}

const NAV_LINKS = [
    { href: "/tool", label: "Tool" },
    { href: "/about", label: "About" },
    { href: "/contact", label: "Contact" },
] satisfies { href: string; label: string }[];

export const NavLinkBar: React.FC<NavLinksProps> = ({ links, mobile = false }) => {
    const containerClasses = mobile
        ? "flex flex-col space-y-4"
        : "hidden md:flex items-center justify-end space-x-4 pr-4 py-4";

    return (
        <div className={containerClasses}>
            {links.map((links) => (
                <LinkButton key={link.href} href={link.href} variant={LinkButtonVariant.NAV_BAR}>
                    {link.label}
                </LinkButton>
            ))}
        </div>
    );
};
