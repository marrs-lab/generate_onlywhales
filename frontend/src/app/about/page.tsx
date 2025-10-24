import React from "react";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";

// TODO: Adding an about page that doesnt just display theme
export default function About() {
    return (
        <main className="relative min-h-screen w-full bg-gradient-to-br from-slate-900 via-blue-900 to-slate-800">
            <NavLinkBar showMenu />
            <div className="m-8 space-y-2">
                <div className="p-2 bg-ocean-50 text-ocean-900">Ocean 50</div>
                <div className="p-2 bg-ocean-100 text-ocean-900">Ocean 100</div>
                <div className="p-2 bg-ocean-200 text-ocean-900">Ocean 200</div>
                <div className="p-2 bg-ocean-300 text-ocean-50">Ocean 300</div>
                <div className="p-2 bg-ocean-400 text-ocean-50">Ocean 400</div>
                <div className="p-2 bg-ocean-500 text-ocean-50">Ocean 500</div>
                <div className="p-2 bg-ocean-600 text-ocean-50">Ocean 600</div>
                <div className="p-2 bg-ocean-700 text-ocean-50">Ocean 700</div>
                <div className="p-2 bg-ocean-800 text-ocean-50">Ocean 800</div>
                <div className="p-2 bg-ocean-900 text-ocean-50">Ocean 900</div>
            </div>
            <div className="pointer-events-none absolute inset-0 bg-black/10" />
        </main>
    );
}
