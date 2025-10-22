import React from "react";
import { InputProps, InputVariant } from "./Input.types";

export const Input: React.FC<InputProps> = ({
    variant = InputVariant.PROMPT,
    label,
    error,
    multiline = false,
    className = "",
    ...props
}) => {
    const baseClasses =
        "px-3 py-2 rounded focus:outline-none transition-colors w-full resize-none border";

    const variantClass = {
        [InputVariant.PROMPT]: "bg-color-ocean-900 text-white border-color-ocean-600",
        [InputVariant.SIMPLE]: "bg-color-ocean-900 text-white border-color-ocean-600",
        [InputVariant.CONTACT]: "bg-color-ocean-900 text-white border-color-ocean-600",
        [InputVariant.ESSAY]: "bg-color-ocean-900 text-white border-color-ocean-600",
    }[variant];

    console.log("Current variant:", variant);
    console.log("Variant class:", variantClass);
    console.log("Available keys:", Object.keys(InputVariant));

    const errorClasses = error ? "border-red-500 focus:ring-red-500 focus:border-red-500" : "";

    const classes = `${baseClasses} ${variantClass} ${errorClasses} ${className}`;

    const InputComponent = multiline || variant === InputVariant.ESSAY ? "textarea" : "input";

    return (
        <div className="w-full">
            {label && <label className="block text-sm font-medium text-white mb-2">{label}</label>}
            <InputComponent
                className={classes}
                {...(InputComponent === "textarea" ? { rows: 4 } : {})}
                {...props}
            />
            {error && <p className="mt-1 text-sm text-red-600">{error}</p>}
        </div>
    );
};
