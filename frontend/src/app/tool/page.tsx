"use client";

import Image from "next/image";
import {
    useCallback,
    useEffect,
    useLayoutEffect,
    useMemo,
    useRef,
    useState,
    type KeyboardEvent,
} from "react";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import SpeciesList from "@/components/SpeciesList";
import { SPECIES } from "@/data/species";
import { config } from "@/lib/config";
import { withAuthHeaders } from "@/lib/auth";
import { ProtectedRoute } from "@/components/ProtectedRoute";
import { WhaleLoadingAnimation } from "@/components/WhaleLoadingAnimation";
import { ModelSelector } from "@/components/molecules/ModelSelector";

const TAG_GROUPS: Record<string, string[]> = {
    View: ["top-down", "side-view"],
    Context: ["underwater", "open ocean"],
    Behavior: ["breaching", "pods", "calf"],
};

type ChatMessage = {
    id: string;
    role: "user" | "tool";
    text?: string;
    imageUrl?: string | null;
    ts: number;
};

export default function ToolPage() {
    const [selectedId, setSelectedId] = useState<string | null>(null);
    const selected = useMemo(() => SPECIES.find((entry) => entry.id === selectedId) ?? null, [selectedId]);

    const [prompt, setPrompt] = useState("");
    const [tags, setTags] = useState<string[]>([]);
    const [isGenerating, setIsGenerating] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [imageSrc, setImageSrc] = useState<string | null>(null);
    const [chat, setChat] = useState<ChatMessage[]>([]);
    const [activeTab, setActiveTab] = useState<null | "tags" | "species" | "model">(null);
    const [selectedModelId, setSelectedModelId] = useState<string | null>(null);

    const toggleTag = useCallback((tag: string) => {
        setTags((current) =>
            current.includes(tag) ? current.filter((value) => value !== tag) : [...current, tag]
        );
    }, []);

    const composedPrompt = useMemo(() => {
        if (!tags.length) return prompt;
        const suffix = tags.map((tag) => `[${tag}]`).join(" ");
        return prompt ? `${prompt} ${suffix}` : suffix;
    }, [prompt, tags]);

    const toothedSpecies = useMemo(
        () =>
            SPECIES.filter(
                (entry) =>
                    ["orca", "sperm"].includes(entry.id) ||
                    /orca|sperm/i.test(entry.common ?? "")
            ),
        []
    );

    const baleenSpecies = useMemo(
        () =>
            SPECIES.filter(
                (entry) =>
                    ["humpback", "blue", "minke", "right"].includes(entry.id) ||
                    /humpback|blue|minke|right/i.test(entry.common ?? "")
            ),
        []
    );

    const handleGenerate = useCallback(async () => {
        const finalPrompt = selected ? `${composedPrompt} (${selected.common})` : composedPrompt;
        if (!finalPrompt.trim()) return;

        setIsGenerating(true);
        setError(null);
        setImageSrc(null);

        try {
            const response = await fetch(`${config.apiUrl}/images/generate`, {
                method: "POST",
                headers: withAuthHeaders({ "Content-Type": "application/json" }),
                body: JSON.stringify({
                    prompt: finalPrompt,
                    species_name: selected?.common ?? null,
                    is_freeform: true,
                    lora_model_id: selectedModelId,
                }),
            });

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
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

    const submitPrompt = useCallback(() => {
        const finalPrompt = selected ? `${composedPrompt} (${selected.common})` : composedPrompt;
        if (!finalPrompt.trim() || isGenerating) return;

        setChat((prev) => [...prev, { id: crypto.randomUUID(), role: "user", text: finalPrompt, ts: Date.now() }]);
        void handleGenerate();
        setActiveTab(null);
    }, [composedPrompt, selected, isGenerating, handleGenerate]);

    const promptRef = useRef<HTMLTextAreaElement | null>(null);
    const autoSize = useCallback(() => {
        const element = promptRef.current;
        if (!element) return;
        element.style.height = "0px";
        element.style.height = `${Math.min(element.scrollHeight, 240)}px`;
    }, []);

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
        const observer = new ResizeObserver(measure);
        observer.observe(node);
        window.addEventListener("resize", measure);
        return () => {
            observer.disconnect();
            window.removeEventListener("resize", measure);
        };
    }, []);

    const onChatScroll = useCallback(() => {
        const el = chatScrollRef.current;
        if (!el) return;
        const threshold = 48;
        const atBottom = el.scrollHeight - el.scrollTop - el.clientHeight <= threshold;
        setStickToBottom(atBottom);
    }, []);

    useEffect(() => {
        if (!stickToBottom) return;
        bottomRef.current?.scrollIntoView({ block: "end", behavior: "smooth" });
    }, [chat.length, imageSrc, dockHeight, stickToBottom]);

    useEffect(() => {
        if (!imageSrc) return;
        setChat((prev) => [...prev, { id: crypto.randomUUID(), role: "tool", imageUrl: imageSrc, ts: Date.now() }]);
    }, [imageSrc]);

    const onPromptKeyDown = useCallback(
        (event: KeyboardEvent<HTMLTextAreaElement>) => {
            if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                submitPrompt();
            }
        },
        [submitPrompt]
    );

    const tagButtonBaseClasses =
        "rounded-full border px-3 py-1.5 text-sm transition focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-white/70";
    const selectedPlaceholder = selected?.common ?? "whale";

    return (
        <ProtectedRoute>
            <div
                role="main"
                aria-labelledby="tool-title"
                aria-describedby="tool-instructions"
                aria-busy={isGenerating}
                className="min-h-screen w-full bg-slate-950/90 text-white"
            >
                <NavLinkBar />

                <p id="tool-instructions" className="sr-only">
                Describe a whale context, optionally add tags or choose a species, then submit to generate.
                </p>

                <div className="relative z-0 w-full pt-20" style={{ height: "calc(100vh - 80px)" }}>
                    <div
                        ref={chatScrollRef}
                        onScroll={onChatScroll}
                        className="absolute inset-0 overflow-y-auto overscroll-contain px-4 pt-6"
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
                                    className={`flex flex-col gap-1 ${msg.role === "user" ? "items-end" : "items-start"}`}
                                >
                                    <div
                                        className={
                                            msg.role === "user"
                                                ? "max-w-[85%] rounded-2xl rounded-tr-sm bg-gradient-to-br from-cyan-400/30 to-cyan-500/20 px-5 py-3 text-white shadow-lg border border-cyan-400/30"
                                                : "max-w-[85%] rounded-2xl rounded-tl-sm bg-gradient-to-br from-white/15 to-white/5 px-5 py-3 text-white shadow-lg border border-white/10"
                                        }
                                    >
                                        {msg.text && (
                                            <p className="whitespace-pre-wrap leading-relaxed text-base">{msg.text}</p>
                                        )}
                                        {msg.imageUrl && (
                                            <div className="mt-3 overflow-hidden rounded-xl border border-white/20 bg-black/20 shadow-xl">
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
                                    <span className="px-2 text-xs text-white/40">
                                        {new Date(msg.ts).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
                                    </span>
                                </div>
                            ))}

                            {isGenerating && (
                                <div className="mr-auto max-w-[85%] rounded-2xl bg-white/5 px-4 py-3">
                                    <WhaleLoadingAnimation />
                                </div>
                            )}

                            {error && <div className="text-sm text-red-400">Error: {error}</div>}
                            <div ref={bottomRef} aria-hidden="true" />
                        </div>
                    </div>

                    <div className="pointer-events-none fixed inset-x-0 bottom-0 z-50 flex items-end justify-center pb-6">
                        <div
                            ref={dockRef}
                            className="pointer-events-auto w-full max-w-3xl px-4 md:px-8 dock-shadow"
                        >
                            <div className="relative rounded-2xl border border-white/15 bg-slate-900/70 p-3 shadow-xl backdrop-blur">
                                <textarea
                                    ref={promptRef}
                                    value={prompt}
                                    onChange={(event) => {
                                        setPrompt(event.target.value);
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
                                        onClick={() => setActiveTab((value) => (value === "tags" ? null : "tags"))}
                                        className={`flex-1 rounded-xl border border-white/15 bg-white/10 px-4 py-2 text-center text-sm text-white transition hover:bg-white/15 ${
                                            activeTab === "tags" ? "bg-white/15" : ""
                                        }`}
                                    >
                                    Preset Tags
                                    </button>
                                    <button
                                        type="button"
                                        onClick={() => setActiveTab((value) => (value === "species" ? null : "species"))}
                                        className={`flex-1 rounded-xl border border-white/15 bg-white/10 px-4 py-2 text-center text-sm text-white transition hover:bg-white/15 ${
                                            activeTab === "species" ? "bg-white/15" : ""
                                        }`}
                                    >
                                    Choose Species
                                    </button>
                                    <ModelSelector
                                        selectedModelId={selectedModelId}
                                        onSelect={setSelectedModelId}
                                        isOpen={activeTab === "model"}
                                        onToggle={() => setActiveTab((v) => (v === "model" ? null : "model"))}
                                    />
                                </div>

                                <button
                                    type="button"
                                    onClick={submitPrompt}
                                    disabled={isGenerating || !composedPrompt.trim()}
                                    className="absolute right-4 top-4 rounded-full bg-cyan-300/90 p-2 text-slate-900 transition active:translate-y-px disabled:cursor-not-allowed disabled:bg-white/30"
                                >
                                    <svg viewBox="0 0 24 24" width="18" height="18" fill="none">
                                        <path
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
                            className="popover-surface fixed left-6 bottom-40 z-50 max-h-[60vh] w-80 overflow-y-auto rounded-2xl border border-white/15 p-4 text-white"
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
                            className="popover-surface fixed right-6 bottom-40 z-50 grid max-h-[70vh] w-[28rem] gap-4 overflow-y-auto rounded-2xl border border-white/15 p-4 text-white md:grid-cols-2"
                        >
                            <div>
                                <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                Toothed Whales
                                </div>
                                <SpeciesList
                                    species={toothedSpecies}
                                    selectedId={selectedId ?? undefined}
                                    onSelect={(id) => {
                                        setSelectedId(id);
                                        setActiveTab(null);
                                    }}
                                    className="max-h-72 overflow-y-auto pr-1"
                                />
                            </div>
                            <div>
                                <div className="mb-2 text-xs uppercase tracking-wider text-white/60">
                                Baleen Whales
                                </div>
                                <SpeciesList
                                    species={baleenSpecies}
                                    selectedId={selectedId ?? undefined}
                                    onSelect={(id) => {
                                        setSelectedId(id);
                                        setActiveTab(null);
                                    }}
                                    className="max-h-72 overflow-y-auto pr-1"
                                />
                            </div>
                        </div>
                    )}
                </div>
            </div>
        </ProtectedRoute>
    );
}
