"use client";

import { useState, type FormEvent } from "react";
import { SPECIES } from "@/data/species";
import { apiService } from "@/lib/api";

type UploadFormProps = {
    className?: string;
};

export function UploadForm({ className }: UploadFormProps) {
    const [speciesId, setSpeciesId] = useState("");
    const [notes, setNotes] = useState("");
    const [consent, setConsent] = useState("creative_commons");
    const [fileName, setFileName] = useState<string | null>(null);
    const [file, setFile] = useState<File | null>(null);
    const [message, setMessage] = useState<string | null>(null);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [isError, setIsError] = useState(false);

    const selectedSpecies = speciesId
        ? SPECIES.find((entry) => entry.id === speciesId)
        : undefined;

    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        if (!file) {
            setMessage("Please choose a file to upload.");
            setIsError(true);
            return;
        }

        const formData = new FormData();
        formData.append("consent", consent);
        if (notes) formData.append("notes", notes);
        if (speciesId && selectedSpecies) {
            formData.append("species_name", selectedSpecies.common);
        }
        formData.append("file", file, file.name);

        setIsSubmitting(true);
        setMessage(null);
        setIsError(false);

        try {
            await apiService.uploadImage(formData);
            setMessage("Upload submitted! We'll review your contribution shortly.");
            setSpeciesId("");
            setNotes("");
            setConsent("creative_commons");
            setFile(null);
            setFileName(null);
        } catch (error) {
            console.error(error);
            setMessage(
                error instanceof Error ? error.message : "Upload failed. Please try again."
            );
            setIsError(true);
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <form
            onSubmit={handleSubmit}
            className={["space-y-6 text-sm text-white", className].filter(Boolean).join(" ")}
            aria-label="upload whale imagery"
        >
            <div className="grid gap-4 md:grid-cols-2">
                <label className="space-y-2">
                    <span className="text-xs uppercase tracking-[0.35em] text-white/60">
                        Species
                    </span>
                    <select
                        value={speciesId}
                        onChange={(event) => setSpeciesId(event.target.value)}
                        className="w-full rounded-xl border border-white/20 bg-slate-950/40 px-4 py-3 text-white outline-none focus:border-cyan-200"
                    >
                        <option value="">Select species</option>
                        {SPECIES.map((entry) => (
                            <option key={entry.id} value={entry.id}>
                                {entry.common}
                            </option>
                        ))}
                    </select>
                </label>
                <label className="space-y-2">
                    <span className="text-xs uppercase tracking-[0.35em] text-white/60">Consent</span>
                    <select
                        value={consent}
                        onChange={(event) => setConsent(event.target.value)}
                        className="w-full rounded-xl border border-white/20 bg-slate-950/40 px-4 py-3 text-white outline-none focus:border-cyan-200"
                    >
                        <option value="creative_commons">Creative Commons</option>
                        <option value="licensed">Licensed</option>
                        <option value="internal_use">Internal only</option>
                    </select>
                </label>
            </div>

            <label className="block space-y-2">
                <span className="text-xs uppercase tracking-[0.35em] text-white/60">Notes</span>
                <textarea
                    value={notes}
                    onChange={(event) => setNotes(event.target.value)}
                    rows={4}
                    className="w-full rounded-xl border border-white/20 bg-slate-950/40 px-4 py-3 text-white outline-none focus:border-cyan-200"
                    placeholder="Equipment, capture context, or behavioral annotations"
                />
            </label>

            <label className="flex cursor-pointer flex-col rounded-2xl border border-dashed border-white/30 bg-slate-950/30 p-6 text-center transition hover:border-cyan-200/70">
                <input
                    type="file"
                    accept="image/*"
                    className="hidden"
                    onChange={(event) => {
                        const selected = event.target.files?.[0] ?? null;
                        setFile(selected);
                        setFileName(selected?.name ?? null);
                    }}
                />
                <span className="text-base font-semibold">
                    {fileName ?? "Drop RAW/JPEG assets or click to browse"}
                </span>
                <span className="mt-2 text-xs text-white/60">Max 100MB per batch</span>
            </label>

            <button
                type="submit"
                className="w-full rounded-2xl bg-cyan-300 px-6 py-3 text-base font-semibold text-slate-900 transition hover:bg-cyan-200 disabled:cursor-not-allowed disabled:bg-white/30"
                disabled={!file || isSubmitting}
            >
                {isSubmitting ? "Uploading..." : "Submit upload"}
            </button>

            {message && (
                <p className={`text-center text-xs ${isError ? "text-red-300" : "text-cyan-100"}`}>
                    {message}
                </p>
            )}
        </form>
    );
}
