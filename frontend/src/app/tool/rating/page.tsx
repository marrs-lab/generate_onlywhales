//ChatGPT 5.1 partially used for API logic generation, human review, addition, modification afterwards.

"use client";

import React, { useEffect, useState } from "react";
import Image from "next/image";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import Stars from "@/components/molecules/Stars";
import TagChip from "@/components/molecules/TagChip";

type SpeciesDefinition = {
    id: number;
    commonName: string;
};

type ApiImage = {
    id: string;
    url: string;
    created_at: string;
    description?: string | null;
};

type ImagesApiResponse = {
    images: ApiImage[];
    total: number;
};

type RatedImage = {
    id: string;
    url: string;
    speciesId: number;
    speciesName: string;
    fromBackend: boolean;
    userRating?: number;
};

const API_BASE_URL =
    process.env.NEXT_PUBLIC_BACKEND_URL && process.env.NEXT_PUBLIC_BACKEND_URL.length > 0
        ? process.env.NEXT_PUBLIC_BACKEND_URL
        : "http://localhost:8000";

const IMAGES_ENDPOINT = `${API_BASE_URL}/api/v1/images/species`;
const RATING_ENDPOINT = `${API_BASE_URL}/api/v1/rating/human-rate-image`;

const SPECIES: SpeciesDefinition[] = [
    { id: 1, commonName: "Humpback Whale" },
    { id: 2, commonName: "Blue Whale" },
    { id: 3, commonName: "Orca" },
    { id: 4, commonName: "Beluga Whale" },
    { id: 5, commonName: "Gray Whale" },
    { id: 6, commonName: "Sperm Whale" },
];

const FALLBACK_IMAGES: RatedImage[] = [
    {
        id: "fallback-humpback-1",
        url: "https://a-z-animals.com/media/2021/07/Humpback-whale.jpg",
        speciesId: 1,
        speciesName: "Humpback Whale",
        fromBackend: false,
    },
    {
        id: "fallback-humpback-2",
        url: "https://i.pinimg.com/736x/58/02/21/58022162a8b5d93f57f513abae2e5433.jpg",
        speciesId: 1,
        speciesName: "Humpback Whale",
        fromBackend: false,
    },
    {
        id: "fallback-blue-1",
        url: "https://environment.co/wp-content/uploads/sites/4/2024/01/squaddeepfx_photorealistic_image_of_a_blue_whale_mother_and_cal_39128ed5-e129-4267-938e-65217468be14.jpg.webp",
        speciesId: 2,
        speciesName: "Blue Whale",
        fromBackend: false,
    },
    {
        id: "fallback-orca-1",
        url: "https://media.istockphoto.com/id/183259442/photo/big-orca-sunset-spyhop.jpg?s=612x612&w=0&k=20&c=YgSrmVxkbfJb73jbaCDDyfaO0DtmyDlzuaMK9VCQAnc=",
        speciesId: 3,
        speciesName: "Orca",
        fromBackend: false,
    },
    {
        id: "fallback-beluga-1",
        url: "https://cdn.britannica.com/82/180382-138-4F5CEAC9/belugas-Canada-birth-young-Hudson-Bay.jpg?w=800&h=450&c=crop",
        speciesId: 4,
        speciesName: "Beluga Whale",
        fromBackend: false,
    },
    {
        id: "fallback-gray-1",
        url: "https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Ballena_gris_adulta_con_su_ballenato.jpg/500px-Ballena_gris_adulta_con_su_ballenato.jpg",
        speciesId: 5,
        speciesName: "Gray Whale",
        fromBackend: false,
    },
    {
        id: "fallback-sperm-1",
        url: "https://cdn.mos.cms.futurecdn.net/ytpk9cyUiMD9uE4h88f6Ja.jpg",
        speciesId: 6,
        speciesName: "Sperm Whale",
        fromBackend: false,
    },
];

type ImageCardProps = {
    image: RatedImage;
    onRate: (image: RatedImage, stars: number) => void;
};

function ImageCard({ image, onRate }: ImageCardProps) {
    const [hoverRating, setHoverRating] = useState<number | null>(null);
    const displayRating = hoverRating ?? image.userRating ?? 0;

    return (
        <div className="group relative aspect-[4/5] overflow-hidden rounded-2xl bg-slate-900/50 ring-1 ring-white/5 shadow-lg shadow-black/40">
            {image.fromBackend ? (
                <Image
                    src={image.url}
                    alt={image.speciesName}
                    fill
                    sizes="(min-width: 1280px) 300px, (min-width: 768px) 240px, 50vw"
                    className="object-cover transition-transform duration-500 group-hover:scale-105"
                />
            ) : (
                <img
                    src={image.url}
                    alt={image.speciesName}
                    className="absolute inset-0 h-full w-full object-cover transition-transform duration-500 group-hover:scale-105"
                />
            )}
            <div className="pointer-events-none absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent opacity-0 transition-opacity duration-300 group-hover:opacity-100" />
            <div className="absolute inset-0 flex flex-col justify-between p-3 opacity-0 transition-opacity duration-300 group-hover:opacity-100">
                <div className="flex justify-center">
                    <TagChip>{image.speciesName}</TagChip>
                </div>
                <div className="flex flex-col gap-2">
                    <div className="flex flex-col items-center gap-1">
                        <span className="text-xs font-medium text-white/70">Rate this image</span>
                        <div className="relative inline-flex items-center gap-2">
                            <Stars rating={displayRating} />
                            <div className="absolute inset-y-0 left-0 right-0 flex">
                                {[1, 2, 3, 4, 5].map((stars) => (
                                    <button
                                        key={stars}
                                        type="button"
                                        className="flex-1"
                                        onMouseEnter={() => setHoverRating(stars)}
                                        onMouseLeave={() => setHoverRating(null)}
                                        onClick={() => onRate(image, stars)}
                                        aria-label={`${stars} star${stars > 1 ? "s" : ""}`}
                                    />
                                ))}
                            </div>
                        </div>
                        <span className="text-xs font-semibold text-cyan-300">
                            {displayRating > 0 ? `${displayRating}/5` : "Tap to rate"}
                        </span>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default function RatingGalleryPage() {
    const [images, setImages] = useState<RatedImage[]>([]);
    const [activeSpeciesIds, setActiveSpeciesIds] = useState<number[]>([]);
    const [loading, setLoading] = useState(false);
    const [errorMessage, setErrorMessage] = useState<string | null>(null);

    useEffect(() => {
        async function loadImages() {
            setLoading(true);
            setErrorMessage(null);
            const speciesList =
                activeSpeciesIds.length > 0
                    ? SPECIES.filter((s) => activeSpeciesIds.includes(s.id))
                    : SPECIES;
            try {
                const next: RatedImage[] = [];
                for (const species of speciesList) {
                    const url = `${IMAGES_ENDPOINT}?species_name=${encodeURIComponent(
                        species.commonName
                    )}&amount=12`;
                    const response = await fetch(url);
                    if (!response.ok) {
                        continue;
                    }
                    const data: ImagesApiResponse = await response.json();
                    data.images.forEach((img) => {
                        next.push({
                            id: img.id,
                            url: img.url,
                            speciesId: species.id,
                            speciesName: species.commonName,
                            fromBackend: true,
                        });
                    });
                }
                if (next.length === 0) {
                    setImages(FALLBACK_IMAGES);
                    setErrorMessage(
                        "Unable to load images from the backend. Showing a fallback gallery instead."
                    );
                } else {
                    setImages(next);
                }
            } catch {
                setImages(FALLBACK_IMAGES);
                setErrorMessage(
                    "Unable to load images from the backend. Showing a fallback gallery instead."
                );
            } finally {
                setLoading(false);
            }
        }

        loadImages();
    }, [activeSpeciesIds]);

    const handleToggleSpecies = (id: number) => {
        setActiveSpeciesIds((prev) =>
            prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]
        );
    };

    const handleRate = async (image: RatedImage, stars: number) => {
        setImages((prev) =>
            prev.map((img) =>
                img.id === image.id
                    ? {
                        ...img,
                        userRating: stars,
                    }
                    : img
            )
        );
        if (!image.fromBackend) {
            setErrorMessage("Sample images cannot be saved to the database.");
            return;
        }
        try {
            const response = await fetch(RATING_ENDPOINT, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    image_id: image.id,
                    rating: stars,
                }),
            });
            if (!response.ok) {
                setErrorMessage("Failed to save rating. Your selection is shown locally only.");
            }
        } catch {
            setErrorMessage("Failed to save rating. Your selection is shown locally only.");
        }
    };

    return (
        <div
            className="min-h-screen text-white"
            style={{
                background: "linear-gradient(to bottom, var(--ocean-start), var(--ocean-end))",
            }}
        >
            <NavLinkBar />
            <main className="mx-auto flex max-w-6xl flex-col items-center gap-4 px-4 pb-16 pt-16 text-center md:px-8">
                <section className="flex flex-col items-center gap-4 animate-fade">
                    <h1 className="splash-text">Help us improve!</h1>
                    <p className="accent-text">
                        Rate some of our images from 1 to 5 stars! Your feedback helps us determine
                        where thresholds are and which images need improvement.
                    </p>
                    <div className="divider" />
                    {loading && (
                        <p className="text-xs font-medium text-[rgba(var(--color-muted-rgb),0.9)]">
                            Resurfacing images...
                        </p>
                    )}
                    {errorMessage && (
                        <p className="max-w-md rounded-md bg-red-500/10 px-3 py-2 text-xs font-medium text-red-300 ring-1 ring-red-500/40 md:text-sm">
                            {errorMessage}
                        </p>
                    )}
                </section>
                <section className="flex w-full flex-col items-center gap-4">
                    <div className="flex flex-wrap justify-center gap-2">
                        {SPECIES.map((species) => {
                            const isActive = activeSpeciesIds.includes(species.id);
                            return (
                                <button
                                    key={species.id}
                                    type="button"
                                    onClick={() => handleToggleSpecies(species.id)}
                                    className="focus:outline-none"
                                >
                                    <span
                                        className={
                                            "inline-flex items-center rounded-full border px-3 py-1 text-xs font-medium transition " +
                                            (isActive
                                                ? "border-[var(--stroke)] bg-[rgba(var(--color-secondary-rgb),0.15)] text-cyan-200 shadow-lg shadow-cyan-500/20"
                                                : "border-white/15 bg-white/5 text-white/80 hover:border-[var(--stroke)] hover:bg-[rgba(var(--color-secondary-rgb),0.1)] hover:text-cyan-100")
                                        }
                                    >
                                        {species.commonName}
                                    </span>
                                </button>
                            );
                        })}
                    </div>
                    <div className="frame-edge w-full rounded-3xl border border-white/10 bg-black/25 p-3 shadow-[0_18px_60px_rgba(0,0,0,0.65)] backdrop-blur animate-fade">
                        {images.length === 0 && !loading && (
                            <div className="flex min-h-[200px] items-center justify-center text-sm text-white/60">
                                No images are available yet.
                            </div>
                        )}
                        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">
                            {images.map((image) => (
                                <ImageCard key={image.id} image={image} onRate={handleRate} />
                            ))}
                        </div>
                    </div>
                </section>
            </main>
        </div>
    );
}
