import React from "react";
import { ButtonVariant, SimpleButtonProps } from "./SimpleButton.types";

export const SimpleButton = ({
    variant = ButtonVariant.PRIMARY,
    children,
    loading = false,
}: SimpleButtonProps) => {
    const baseClasses = "px-4 py-2 rounded focus:outline-none";
    const variantClasses = {
        [ButtonVariant.PRIMARY]: "bg-blue-500 text-white",
        [ButtonVariant.SECONDARY]: "bg-gray-500 text-white",
        [ButtonVariant.TERTIARY]: "bg-transparent text-blue-500",
    }[variant];

    return (
        <button className={`${baseClasses} ${variantClasses}`} disabled={loading}>
            {loading ? "Loading..." : children}
        </button>
    );
};
