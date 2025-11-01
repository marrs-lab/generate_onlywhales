import Link from "next/link";
import React from "react";
import { LinkButtonProps, LinkButtonVariant } from "./LinkButton.types";

export const LinkButton: React.FC<LinkButtonProps> = ({
    variant = LinkButtonVariant.PRIMARY,
    children,
    href,
    className = "",
}) => {
    const baseClasses =
        "px-4 py-2 rounded focus:outline-none inline-block text-center transition-colors";
    const variantClass = {
        [LinkButtonVariant.PRIMARY]: "bg-blue-500 text-white hover:bg-blue-600",
        [LinkButtonVariant.NAV_BAR]:
            "inline-flex items-center rounded-full border border-white/25 bg-white/15 px-4 py-2 text-sm font-semibold text-white shadow-sm backdrop-blur transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white/80 hover:border-white/40 hover:bg-white/25 md:text-base",
        [LinkButtonVariant.HIGHLIGHT]:
            "inline-flex items-center justify-center rounded-full bg-[#BFC9D1] px-6 py-3 text-sm font-semibold text-slate-900/90 shadow-sm transition hover:brightness-110 active:translate-y-px md:text-base",
    }[variant];

    return (
        <Link href={href} className={`${baseClasses} ${variantClass} ${className}`}>
            {children}
        </Link>
    );
};
