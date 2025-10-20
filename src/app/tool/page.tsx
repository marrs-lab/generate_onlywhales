"use client";

import Image from "next/image";
import Link from "next/link";
import { useCallback, useMemo, useRef, useState, type MouseEvent } from "react";

import SpeciesDetail from "@/components/SpeciesDetail";
import SpeciesList from "@/components/SpeciesList";
import { SPECIES } from "@/data/species";

const MIN_LEFT_PERCENT = 26;
const MAX_LEFT_PERCENT = 70;
const DEFAULT_LEFT_PERCENT = 38;

const DEFAULT_TAGS = [
    "pods",
    "top-down",
    "underwater",
    "breaching",
    "calf",
    "side-view",
    "open ocean",
];

export default function ToolPage() {
    const [leftPercent, setLeftPercent] = useState(DEFAULT_LEFT_PERCENT);
    const isDragging = useRef(false);

    const handleMouseDown = useCallback(() => {
        isDragging.current = true;
    }, []);

    const handleMouseUp = useCallback(() => {
        isDragging.current = false;
    }, []);

    const handleMouseMove = useCallback((event: MouseEvent<HTMLDivElement>) => {
        if (!isDragging.current) {
            return;
        }

        const { left, width } = event.currentTarget.getBoundingClientRect();
        const percent = ((event.clientX - left) / width) * 100;
        const clamped = Math.min(MAX_LEFT_PERCENT, Math.max(MIN_LEFT_PERCENT, percent));
        setLeftPercent(clamped);
    }, []);

    const [selectedId, setSelectedId] = useState<string | null>(null);
    const selected = useMemo(
        () => SPECIES.find((species) => species.id === selectedId) ?? null,
        [selectedId]
    );

    const [prompt, setPrompt] = useState("");
    const [tags, setTags] = useState<string[]>([]);

    const toggleTag = useCallback((tag: string) => {
        setTags((current) =>
            current.includes(tag) ? current.filter((value) => value !== tag) : [...current, tag]
        );
    }, []);

    const composedPrompt = useMemo(() => {
        if (!tags.length) {
            return prompt;
        }

        const suffix = tags.map((tag) => `[${tag}]`).join(" ");
        return prompt ? `${prompt} ${suffix}` : suffix;
    }, [prompt, tags]);

    const [isGenerating, setIsGenerating] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [imageSrc, setImageSrc] = useState<string | null>(null);

    const handleGenerate = useCallback(async () => {
        const finalPrompt = selected ? `${composedPrompt} (${selected.common})` : composedPrompt;
        if (!finalPrompt.trim()) {
            return;
        }

        setIsGenerating(true);
        setError(null);
        setImageSrc(null);

        try {
            const response = await fetch("/api/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ prompt: finalPrompt }),
            });

            const data = await response.json();
            if (!response.ok) {
                throw new Error(data?.error ?? "Generation failed");
            }

            setImageSrc(`data:${data.mimeType};base64,${data.imageBase64}`);
        } catch (cause) {
            const message = cause instanceof Error ? cause.message : String(cause);
            setError(message);
        } finally {
            setIsGenerating(false);
        }
    }, [composedPrompt, selected]);

    const tagButtonBaseClasses =
        "rounded-full border px-3 py-1.5 text-sm transition focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-white/70";
    const selectedPlaceholder = selected?.common ?? "whale";

    return (
        <div
            className="min-h-screen w-full bg-slate-950/90 text-white"
            onMouseMove={handleMouseMove}
            onMouseUp={handleMouseUp}
            onMouseLeave={handleMouseUp}
        >
            <header className="relative z-20 flex items-center justify-between border-b border-white/10 bg-slate-900/60 px-4 py-3 backdrop-blur md:px-6">
                <button
                    className="inline-flex items-center gap-2 rounded-lg border border-white/15 bg-white/10 px-3 py-2 text-sm text-white hover:bg-white/15"
                    title="Navigation (coming soon)"
                    type="button"
                >
                    <svg
                        width="18"
                        height="18"
                        viewBox="0 0 24 24"
                        className="opacity-80"
                        aria-hidden
                    >
                        <path d="M4 6h16M4 12h16M4 18h16" stroke="currentColor" strokeWidth="2" />
                    </svg>
                    Menu (soon)
                </button>
                <div className="font-bold tracking-wide text-white/90">Ecoloop AI — Tool</div>
                <Link
                    href="/"
                    className="rounded-full border border-white/15 bg-white/10 px-3 py-2 text-sm text-white hover:bg-white/15"
                >
                    Home
                </Link>
            </header>

            <div className="relative z-0 w-full" style={{ height: "calc(100vh - 56px)" }}>
                <aside
                    className="absolute left-0 top-0 h-full overflow-y-auto border-r border-white/10 bg-slate-900/40"
                    style={{ width: `${leftPercent}%` }}
                >
                    <div className="space-y-5 p-4">
                        {selected ? (
                            <SpeciesDetail species={selected} onBack={() => setSelectedId(null)} />
                        ) : (
                            <>
                                <div className="text-xs uppercase tracking-wider text-white/60">
                                    Choose species
                                </div>
                                <SpeciesList
                                    species={SPECIES}
                                    onSelect={(id) => setSelectedId(id)}
                                />
                            </>
                        )}
                    </div>
                </aside>

                <div
                    onMouseDown={handleMouseDown}
                    className="group absolute top-0 h-full w-6 -translate-x-1/2 cursor-col-resize"
                    style={{ left: `${leftPercent}%` }}
                >
                    <div className="absolute inset-y-0 left-1/2 h-full w-px -translate-x-1/2 rounded bg-white/25" />
                    <div className="absolute left-1/2 top-1/2 h-10 w-2 -translate-x-1/2 -translate-y-1/2 rounded bg-white/60 opacity-0 transition group-hover:opacity-90" />
                </div>

                <section
                    className="absolute right-0 top-0 h-full overflow-y-auto"
                    style={{ width: `${100 - leftPercent}%` }}
                >
                    <div className="p-5 md:p-7">
                        <div className="mb-4 text-xs uppercase tracking-wider text-white/60">
                            Prompt
                        </div>

                        <textarea
                            value={prompt}
                            onChange={(event) => setPrompt(event.target.value)}
                            placeholder={`Describe a ${selectedPlaceholder}…`}
                            className="min-h-[120px] w-full rounded-xl border border-white/10 bg-slate-900/50 p-4 outline-none transition focus:border-white/30"
                        />

                        <div className="mt-5">
                            <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                Tags (toggle)
                            </div>
                            <div className="flex flex-wrap gap-2">
                                {DEFAULT_TAGS.map((tag) => {
                                    const isActive = tags.includes(tag);
                                    const tagClasses = isActive
                                        ? `${tagButtonBaseClasses} border-cyan-300/60 bg-cyan-400/20 text-white`
                                        : `${tagButtonBaseClasses} border-white/15 bg-white/10 text-white/85 hover:bg-white/15`;

                                    return (
                                        <button
                                            key={tag}
                                            type="button"
                                            onClick={() => toggleTag(tag)}
                                            className={tagClasses}
                                            aria-pressed={isActive}
                                        >
                                            {tag}
                                        </button>
                                    );
                                })}
                            </div>
                        </div>

                        <div className="mt-6 space-y-2">
                            <button
                                type="button"
                                onClick={handleGenerate}
                                disabled={isGenerating || !composedPrompt.trim()}
                                className="inline-flex items-center justify-center rounded-lg bg-cyan-300 px-5 py-3 font-semibold text-slate-900 shadow transition hover:brightness-105 active:translate-y-px disabled:cursor-not-allowed disabled:opacity-60"
                            >
                                {isGenerating ? "Generating…" : "Generate"}
                            </button>
                            {error && <div className="text-sm text-rose-300">Error: {error}</div>}
                        </div>

                        {imageSrc && (
                            <div className="mt-6">
                                <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                    Result
                                </div>
                                <div className="w-full max-w-[640px]">
                                    <Image
                                        src={imageSrc}
                                        alt="Generated whale"
                                        width={1280}
                                        height={720}
                                        sizes="(max-width: 768px) 100vw, 640px"
                                        className="h-auto w-full rounded-xl border border-white/10 bg-white/5"
                                        unoptimized
                                    />
                                </div>
                            </div>
                        )}
                    </div>
                </section>
            </div>
        </div>
    );
}
