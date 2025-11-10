"use client";

import { ButtonVariant, SimpleButton } from "@/components/atoms/SimpleButton";
import React, { useRef, useState } from "react";

interface UploadFormProps {
    className?: string;
}

export const UploadForm: React.FC<UploadFormProps> = ({ className = "" }) => {
    const [files, setFiles] = useState<File[]>([]);
    const fileInputRef = useRef<HTMLInputElement | null>(null);

    const onFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        setFiles(Array.from(e.target.files ?? []));
    };

    const onDrop = (e: React.DragEvent<HTMLDivElement>) => {
        e.preventDefault();
        setFiles(Array.from(e.dataTransfer.files ?? []));
    };

    const openFileDialog = () => {
        fileInputRef.current?.click();
    };

    return (
        <div className={`space-y-4 ${className}`}>
            <div
                onDragOver={(e) => e.preventDefault()}
                onDrop={onDrop}
                className="rounded-xl border-2 border-dashed border-white/25 bg-white/5 p-8 text-center"
            >
                <p className="text-lg text-white/90">Drag & Drop Here</p>
                <p className="mt-1 text-white/80">or click the browse button.</p>

                <input
                    ref={fileInputRef}
                    type="file"
                    className="hidden"
                    multiple
                    accept=".jpg,.jpeg,.png,.webp,.tif"
                    onChange={onFileChange}
                    tabIndex={-1}
                />

                <SimpleButton
                    type="button"
                    onClick={openFileDialog}
                    variant={ButtonVariant.TERTIARY}
                    className="mt-4 border border-white/20 bg-white/10 px-4 py-2 text-white hover:bg-white/20"
                >
                    Browse…
                </SimpleButton>

                {files.length > 0 && (
                    <ul className="mt-4 max-h-32 overflow-auto text-left text-sm text-white/85">
                        {files.map((f) => (
                            <li key={f.name} className="truncate">
                                {f.name}
                            </li>
                        ))}
                    </ul>
                )}
            </div>
        </div>
    );
};
