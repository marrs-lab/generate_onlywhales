"use client";

import type { Species } from "../data/species";
import SpeciesCard from "./SpeciesCard";

type SpeciesListProps = {
    species: Species[];
    selectedId?: string;
    onSelect: (id: string) => void;
};

export default function SpeciesList({ species, selectedId, onSelect }: SpeciesListProps) {
    return (
        <div className="grid grid-cols-1 gap-2">
            {species.map((entry) => (
                <SpeciesCard
                    key={entry.id}
                    species={entry}
                    active={selectedId === entry.id}
                    onClick={() => onSelect(entry.id)}
                />
            ))}
        </div>
    );
}
