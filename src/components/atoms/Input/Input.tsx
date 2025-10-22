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
        "border rounded-md focus:outline-none focus:ring-2 focus:ring-whale-500 focus:border-whale-500 transition-colors";

    const variantClasses = {
        prompt: "px-3 py-2 text-sm",
        contact: "px-4 py-4 text-lg min-h-[120px]",
    };

    const errorClasses = error
        ? "border-red-500 focus:ring-red-500 focus:border-red-500"
        : "border-secondary-300";

    const classes = `${baseClasses} ${variantClasses[variant]} ${errorClasses} ${className}`;

    const InputComponent = multiline || variant === InputVariant.CONTACT ? "textarea" : "input";

    return (
        <div className="w-full">
            {label && (
                <label className="block text-sm font-medium text-secondary-700 mb-2">{label}</label>
            )}
            <InputComponent
                className={classes}
                {...(InputComponent === "textarea" ? { rows: 4 } : {})}
                {...props}
            />
            {error && <p className="mt-1 text-sm text-red-600">{error}</p>}
        </div>
    );
};
