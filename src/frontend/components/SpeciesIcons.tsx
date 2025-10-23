"use client";

import { type PropsWithChildren, type SVGProps } from "react";

type IconProps = SVGProps<SVGSVGElement>;

function BaseIcon({ children, ...props }: PropsWithChildren<IconProps>) {
    return (
        <svg
            viewBox="0 0 120 60"
            fill="none"
            stroke="currentColor"
            strokeWidth={2}
            strokeLinecap="round"
            {...props}
        >
            {children}
        </svg>
    );
}

export function HumpbackIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M8 38c18-18 52-26 88-22 7 1 9 8 2 12-20 12-58 16-90 12" />
            <path d="M75 28c8 8 18 12 28 13" />
            <path d="M40 33c-5 6-12 10-20 12" />
        </BaseIcon>
    );
}

export function BlueIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M6 36c26-14 55-20 104-18 5 0 6 6 1 9-22 12-57 13-105 9" />
            <path d="M92 28c6 3 11 5 16 6" />
        </BaseIcon>
    );
}

export function OrcaIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M10 38c16-14 44-20 72-18 10 1 18 6 20 12-15 7-40 10-68 10" />
            <path d="M70 22c-1 5-1 9 0 13" />
            <path d="M82 18c2 6 5 10 10 14" />
        </BaseIcon>
    );
}

export function BelugaIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M10 36c20-10 44-14 72-12 6 1 8 6 3 9-15 8-41 9-75 7" />
            <path d="M24 34c2 4 2 7 0 10" />
        </BaseIcon>
    );
}

export function GrayIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M8 36c22-10 50-14 92-12 6 0 7 6 0 9-22 8-54 10-92 7" />
            <path d="M48 32c-3 4-7 7-12 9" />
        </BaseIcon>
    );
}

export function SpermIcon(props: IconProps) {
    return (
        <BaseIcon {...props}>
            <path d="M10 36c26-12 50-16 74-16 14 0 20 8 6 14-18 8-44 10-80 8" />
            <path d="M82 20c8 1 16 4 22 8" />
        </BaseIcon>
    );
}

export function getSpeciesIcon(id: string) {
    const className = "shrink-0 text-cyan-300";

    switch (id) {
        case "humpback":
            return <HumpbackIcon className={className} />;
        case "blue":
            return <BlueIcon className={className} />;
        case "orca":
            return <OrcaIcon className={className} />;
        case "beluga":
            return <BelugaIcon className={className} />;
        case "gray":
            return <GrayIcon className={className} />;
        case "sperm":
            return <SpermIcon className={className} />;
        default:
            return <HumpbackIcon className={className} />;
    }
}
