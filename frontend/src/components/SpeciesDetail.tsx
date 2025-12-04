"use client";

import Image from "next/image";
import { useEffect, useState } from "react";
import type { Species } from "@/data/species";
import { apiService, ImageForDisplayResponse } from "@/lib/api";

type SpeciesDetailProps = {
    species: Species;
    onBack: () => void;
};

export default function SpeciesDetail({ species, onBack }: SpeciesDetailProps) {
    const [images, setImages] = useState<ImageForDisplayResponse[]>([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        let isMounted = true;
        const fetchImages = async () => {
            setLoading(true);
            setError(null);

            try {
                const response = await apiService.getImagesBySpecies(species.common);
                if (!isMounted) return;
                setImages(response.images ?? []);
                if ((response.images ?? []).length === 0) {
                    setError("No approved images yet for this species.");
                }
            } catch (err) {
                console.error("Error fetching images:", err);
                if (isMounted) {
                    setError(`Failed to load images for ${species.common}`);
                    setImages([]);
                }
            } finally {
                if (isMounted) {
                    setLoading(false);
                }
            }
        };

        fetchImages();
        return () => {
            isMounted = false;
        };
    }, [species.common]);

    return (
        <div className="space-y-4">
            <div className="flex items-center gap-3">
                <button
                    type="button"
                    onClick={onBack}
                    className="rounded-md border border-white/15 bg-white/10 px-3 py-1.5 text-sm hover:bg-white/15"
                >
                    ← Back
                </button>
                <div>
                    <div className="text-lg font-semibold">{species.common}</div>
                    <div className="text-sm italic text-white/70">{species.sci}</div>
                </div>
            </div>

            <div className="flex items-center gap-4 text-sm text-white/80">
                <div>Average Rating: ⭐️⭐️⭐️☆ ☆ (3/5)</div>
                <div>Average CLIP Similarity: 70</div>
            </div>

            <div className="flex flex-wrap gap-2">
                {["ocean", "whale", "wildlife"].map((tag) => (
                    <span
                        key={tag}
                        className="rounded-full border border-white/15 bg-white/10 px-2 py-1 text-xs text-white/85"
                    >
                        {tag}
                    </span>
                ))}
            </div>

            {loading && <p className="text-sm text-white/70">Loading curated imagery…</p>}
            {error && !loading && <p className="text-sm text-red-200">{error}</p>}

            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                {images.map((image, index) => (
                    <div
                        key={image.url}
                        className="overflow-hidden rounded-lg border border-white/10 bg-white/5"
                    >
                        <Image
                            src={image.url}
                            alt={`${species.common} image ${index + 1}`}
                            width={800}
                            height={600}
                            sizes="(max-width: 768px) 100vw, 50vw"
                            className="h-auto w-full"
                            unoptimized
                        />
                    </div>
                ))}
            </div>

            <p className="text-sm leading-relaxed text-white/80">
                A placeholder description for the {species.common}. This section will contain
                details about the images and the species. Content is static for now until database
                is completely implemented.
            </p>
        </div>
    );
}
