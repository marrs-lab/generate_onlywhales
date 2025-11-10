"use client";

import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import Image from "next/image";
import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";

// import SpeciesDetail from "@/components/SpeciesDetail";
import SpeciesList from "@/components/SpeciesList";
import { SPECIES } from "@/data/species";
import { config } from "@/lib/config";

/* const MIN_LEFT_PERCENT = 26;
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
]; */

export default function ToolPage() {
    /* const [leftPercent, setLeftPercent] = useState(DEFAULT_LEFT_PERCENT);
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
    }, []); */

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
            // TODO: add proper backend API integration
            // const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL; // or localhost

            const response = await fetch(`${config.apiUrl}/v1/images/generate`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    prompt: finalPrompt,
                    species_name: selected?.common ?? null,
                    is_freeform: true,
                }),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || "Generation failed");
            }

            const data = await response.json();

            if (data.success && data.image_url) {
                setImageSrc(data.image_url);
            } else {
                throw new Error("No image URL found in response");
            }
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

    type ChatMessage = {
        id: string;
        role: "user" | "tool";
        text?: string;
        imageUrl?: string | null;
        ts: number;
    };

    const [chat, setChat] = useState<ChatMessage[]>([]);

    const [activeTab, setActiveTab] = useState<null | "tags" | "species">(null);

    const promptRef = useRef<HTMLTextAreaElement | null>(null);
    const autoSize = useCallback(() => {
        const e = promptRef.current;
        if (!e) return;
        e.style.height = "0px";
        e.style.height = Math.min(e.scrollHeight, 240) + "px";
    }, []);

    //TODO Add more tags and groups later
    const TAG_GROUPS: Record<string, string[]> = useMemo(
        () => ({
            View: ["top-down", "side-view"],
            Context: ["underwater", "open ocean"],
            Behavior: ["breaching", "pods", "calf"],
        }),
        []
    );

    const toothedSpecies = useMemo(() => {
        return SPECIES.filter(
            (i: any) =>
                i.suborder === "TBD" ||
                i.type === "toothed" ||
                ["orca", "sperm"].includes(i.id) ||
                /orca|sperm/i.test(i.common ?? "")
        );
    }, []);
    const baleenSpecies = useMemo(() => {
        return SPECIES.filter(
            (i: any) =>
                i.suborder === "TBD" ||
                i.type === "baleen" ||
                ["humpback", "blue", "minke", "right"].includes(i.id) ||
                /humpback|blue|minke|right/i.test(i.common ?? "")
        );
    }, []);

    const submitPrompt = useCallback(() => {
        const finalPrompt = selected ? `${composedPrompt} (${selected.common})` : composedPrompt;
        if (!finalPrompt.trim() || isGenerating) return;

        setChat((prev) => [
            ...prev,
            { id: crypto.randomUUID(), role: "user", text: finalPrompt, ts: Date.now() },
        ]);

        void handleGenerate();
        setActiveTab(null);
    }, [composedPrompt, selected, isGenerating, handleGenerate]);

    const chatScrollRef = useRef<HTMLDivElement | null>(null);
    const dockRef = useRef<HTMLDivElement | null>(null);
    const [dockHeight, setDockHeight] = useState(0);
    const bottomRef = useRef<HTMLDivElement | null>(null);
    const [stickToBottom, setStickToBottom] = useState(true);

    useLayoutEffect(() => {
        const node = dockRef.current;
        if (!node) return;

        const measure = () => {
            const rect = node.getBoundingClientRect();
            setDockHeight(Math.ceil(rect.height + 8));
        };

        measure();

        const i = new ResizeObserver(measure);
        i.observe(node);

        window.addEventListener("resize", measure);
        return () => {
            i.disconnect();
            window.removeEventListener("resize", measure);
        };
    }, []);

    const onChatScroll = useCallback(() => {
        const e = chatScrollRef.current;
        if (!e) return;
        const threshold = 48;
        const atBottom = e.scrollHeight - e.scrollTop - e.clientHeight <= threshold;
        setStickToBottom(atBottom);
    }, []);

    useEffect(() => {
        if (!stickToBottom) return;
        bottomRef.current?.scrollIntoView({ block: "end", behavior: "smooth" });
    }, [chat.length, imageSrc, dockHeight, stickToBottom]);

    useEffect(() => {
        if (!imageSrc) return;
        setChat((prev) => [
            ...prev,
            { id: crypto.randomUUID(), role: "tool", imageUrl: imageSrc, ts: Date.now() },
        ]);
    }, [imageSrc]);

    const onPromptKeyDown = useCallback(
        (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                submitPrompt();
            }
        },
        [submitPrompt]
    );

    return (
        <div
            role="main"
            aria-labelledby="tool-title"
            aria-describedby="tool-instructions"
            aria-busy={isGenerating}
            className="min-h-screen w-full bg-slate-950/90 text-white"
            /* onMouseMove={handleMouseMove}
            onMouseUp={handleMouseUp}
            onMouseLeave={handleMouseUp} */
        >
            <NavLinkBar />

            {/* <p id="tool-instructions" className="sr-only">
                First choose a whale species from the list. Next, enter a description in the prompt
                box. Finally, press Generate to create an image.
            </p> */}

            <div className="relative z-0 w-full" style={{ height: "calc(100vh - 56px)" }}>
                {/* <aside
                    id="species-panel"
                    aria-label="pick a species here"
                    className="absolute left-0 top-0 h-full overflow-y-auto border-r border-white/10 bg-slate-900/40"
                    style={{ width: `${leftPercent}%` }}
                >
                    <div className="space-y-5 p-4">
                        {selected ? (
                            <SpeciesDetail species={selected} onBack={() => setSelectedId(null)} />
                        ) : (
                            <>
                                <div
                                    id="species-heading"
                                    role="heading"
                                    aria-level={2}
                                    className="text-xs uppercase tracking-wider text-white/60"
                                >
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
                    role="separator"
                    aria-label="resize panels"
                    aria-orientation="vertical"
                    aria-controls="species-panel generator-panel"
                    aria-valuemin={MIN_LEFT_PERCENT}
                    aria-valuemax={MAX_LEFT_PERCENT}
                    aria-valuenow={Math.round(leftPercent)}
                    tabIndex={0}
                    className="group absolute top-0 h-full w-6 -translate-x-1/2 cursor-col-resize"
                    style={{ left: `${leftPercent}%` }}
                >
                    <div className="absolute inset-y-0 left-1/2 h-full w-px -translate-x-1/2 rounded bg-white/25" />
                    <div className="absolute left-1/2 top-1/2 h-10 w-2 -translate-x-1/2 -translate-y-1/2 rounded bg-white/60 opacity-0 transition group-hover:opacity-90" />
                </div>

                <section
                    id="generator-panel"
                    role="region"
                    aria-labelledby="prompt-heading"
                    className="absolute right-0 top-0 h-full overflow-y-auto"
                    style={{ width: `${100 - leftPercent}%` }}
                >
                    <div className="p-5 md:p-7">
                        <div id="tool-title" role="heading" aria-level={1} className="sr-only">
                            Whale image generation tool
                        </div>

                        <div
                            id="prompt-heading"
                            role="heading"
                            aria-level={2}
                            className="mb-4 text-xs uppercase tracking-wider text-white/60"
                        >
                            Prompt
                        </div>

                        <textarea
                            aria-labelledby="prompt-heading"
                            aria-describedby="prompt-help"
                            value={prompt}
                            onChange={(event) => setPrompt(event.target.value)}
                            placeholder={`Describe a ${selectedPlaceholder}…`}
                            className="min-h-[120px] w-full rounded-xl border border-white/10 bg-slate-900/50 p-4 outline-none transition focus:border-white/30"
                        />
                        <p id="prompt-help" className="sr-only">
                            Enter a description for the image you want to generate.
                        </p>

                        <div className="mt-5">
                            <div
                                id="tags-heading"
                                role="heading"
                                aria-level={3}
                                className="mb-2 text-xs uppercase tracking-wider text-white/60"
                            >
                                Tags (toggle)
                            </div>
                            <div
                                className="flex flex-wrap gap-2"
                                role="group"
                                aria-labelledby="tags-heading"
                            >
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
                                            aria-label={`Toggle tag ${tag}`}
                                        >
                                            {tag}
                                        </button>
                                    );
                                })}
                            </div>
                        </div>

                        <div className="mt-6 space-y-2">
                            <div role="status" aria-live="polite" className="sr-only">
                                {isGenerating ? "Generating" : "Idle"}
                            </div>
                            <button
                                type="button"
                                onClick={handleGenerate}
                                disabled={isGenerating || !composedPrompt.trim()}
                                aria-disabled={isGenerating || !composedPrompt.trim()}
                                aria-label="button to generate whale image"
                                className="inline-flex items-center justify-center rounded-lg bg-cyan-300 px-5 py-3 font-semibold text-slate-900 shadow transition hover:brightness-105 active:translate-y-px disabled:cursor-not-allowed disabled:opacity-60"
                            >
                                {isGenerating ? "Generating…" : "Generate"}
                            </button>
                            {error && (
                                <div role="alert" className="text-sm text-rose-300">
                                    Error: {error}
                                </div>
                            )}
                        </div>

                        {imageSrc && (
                            <div className="mt-6" role="region" aria-labelledby="result-heading">
                                <div
                                    id="result-heading"
                                    role="heading"
                                    aria-level={2}
                                    className="mb-2 text-xs uppercase tracking-wider text-white/60"
                                >
                                    Result
                                </div>
                                <div className="w-full max-w-[640px]">
                                    <Image
                                        src={imageSrc}
                                        alt="a generated whale image"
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
                </section> */}

                <div
                    onScroll={onChatScroll}
                    className="absolute inset-0 overflow-y-auto overscroll-contain scroll-smooth px-4 pt-6"
                    style={{ paddingBottom: dockHeight }}
                >
                    <div className="mx-auto flex w-full max-w-3xl flex-col gap-4">
                        <div id="tool-title" className="sr-only">
                            Whale Image Generation
                        </div>

                        {chat.length === 0 && (
                            <div className="text-center text-white/60">
                                Describe something in the prompt below, then press enter to submit!
                            </div>
                        )}

                        {chat.map((msg) => (
                            <div
                                key={msg.id}
                                className={
                                    msg.role === "user"
                                        ? "ml-auto max-w-[85%] rounded-2xl bg-cyan-400/20 px-4 py-3 text-white"
                                        : "mr-auto max-w-[85%] rounded-2xl bg-white/10 px-4 py-3 text-white"
                                }
                            >
                                {!!msg.text && (
                                    <p className="whitespace-pre-wrap leading-relaxed">{msg.text}</p>
                                )}
                                {!!msg.imageUrl && (
                                    <div className="mt-2 overflow-hidden rounded-xl border border-white/10 bg-white/5">
                                        <Image
                                            src={msg.imageUrl}
                                            alt="generated whale image"
                                            width={1280}
                                            height={720}
                                            sizes="(max-width: 768px) 100vw, 640px"
                                            className="h-auto w-full"
                                        />
                                    </div>
                                )}
                            </div>
                        ))}

                        {error && (
                            <div className="text-sm text-red">
                                Error: {error}
                            </div>
                        )}
                    </div>
                </div>

                <div className="pointer-events-none fixed inset-x-0 bottom-0 z-50 flex items-end justify-center pb-6">
                    <div className="pointer-events-auto w-full max-w-3xl px-4 md:px-8">
                        <div className="relative rounded-2xl border border-white/15 bg-slate-900/70 p-3 shadow-xl backdrop-blur">
                            <textarea
                                value={prompt}
                                onChange={(e) => {
                                    setPrompt(e.target.value);
                                    autoSize();
                                }}
                                onInput={autoSize}
                                onKeyDown={onPromptKeyDown}
                                placeholder={`Describe a ${selectedPlaceholder}!`}
                                className="max-h-60 w-full resize-none rounded-xl bg-transparent p-3 pr-16 text-white placeholder:text-white/40 outline-none"
                                rows={1}
                            />

                            <div className="mt-2 flex items-center justify-center gap-3">
                                <button
                                    type="button"
                                    onClick={() => setActiveTab((x) => (x === "tags" ? null : "tags"))}
                                    className={`flex-1 rounded-xl border border-white/15 bg-white/10 px-4 py-2 text-center text-sm text-white transition hover:bg-white/15 ${
                                        activeTab === "tags" ? "bg-white/15" : ""}`}
                                >
                                    Preset Tags
                                </button>
                                <button
                                    type="button"
                                    onClick={() =>
                                        setActiveTab((x) => (x === "species" ? null : "species"))
                                    }
                                    className={`flex-1 rounded-xl border border-white/15 bg-white/10 px-4 py-2 text-center text-sm text-white transition hover:bg-white/15 ${
                                        activeTab === "species" ? "bg-white/15" : ""}`}
                                >
                                    Choose Species
                                </button>
                            </div>

                            <button
                                type="button"
                                onClick={submitPrompt}
                                disabled={isGenerating || !composedPrompt.trim()}
                                className="absolute right-4 top-4 rounded-full bg-cyan-300/90 p-2 text-slate-900 transition active:translate-y-px"
                            >
                                <svg viewBox="0 0 24 24" width="18" height="18" fill="none">
                                    <path
                                    //asked Gemini for help with arrow design subpaths
                                        d="M5 12h14M13 5l7 7-7 7"
                                        stroke="currentColor"
                                        strokeWidth="2"
                                        strokeLinecap="round"
                                        strokeLinejoin="round"
                                    />
                                </svg>
                            </button>
                        </div>
                    </div>
                </div>

                {activeTab === "tags" && (
                    <div
                        id="tags-popover"
                        className="fixed left-6 bottom-40 z-50 max-h-[60vh] w-90 rounded-2xl border border-white/15 p-4 text-white"
                    >
                        {Object.entries(TAG_GROUPS).map(([group, list]) => (
                            <div key={group} className="mb-3">
                                <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                    {group}
                                </div>
                                <div className="flex flex-wrap gap-2">
                                    {list.map((tag) => {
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
                                                aria-label={`Toggle tag ${tag}`}
                                            >
                                                {tag}
                                            </button>
                                        );
                                    })}
                                </div>
                            </div>
                        ))}
                    </div>
                )}

                {activeTab === "species" && (
                    <div
                        id="species-popover"
                        className="fixed right-6 bottom-40 z-50 grid max-h=[70vh] w-180 gap-4 rounded-2xl border border-white/15 p-4 text-white md:grid-cols-2"
                    >
                        <div>
                            <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                Toothed Whales
                            </div>
                            <SpeciesList
                                species={toothedSpecies}
                                onSelect={(id) => {
                                    setSelectedId(id);
                                    setActiveTab(null);
                                }}
                            />
                        </div>
                        <div>
                            <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                Baleen Whales
                            </div>
                            <SpeciesList
                                species={baleenSpecies}
                                onSelect={(id) => {
                                    setSelectedId(id);
                                    setActiveTab(null);
                                }}
                            />
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}