import React from "react";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";

export default function Contact() {
    return (
        <main className="relative min-h-screen w-full bg-right-top bg-cover bg-no-repeat">
            <NavLinkBar showMenu />

            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
