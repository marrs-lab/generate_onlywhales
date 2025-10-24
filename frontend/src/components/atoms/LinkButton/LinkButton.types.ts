import React from "react";

export enum LinkButtonVariant {
    PRIMARY = "primary",
    NAV_BAR = "nav_bar",
    HIGHLIGHT = "highlight",
    //more types as needed
}

export interface LinkButtonProps extends React.AnchorHTMLAttributes<HTMLAnchorElement> {
    variant?: LinkButtonVariant;
    children: React.ReactNode;
    loading?: boolean;
    href: string;
}
