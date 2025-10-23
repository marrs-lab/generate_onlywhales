import React from "react";

// TODO: export types
interface MenuButtonProps {
    onClick?: () => void;
    disabled?: boolean;
    className?: string;
}

// TODO: build as molecule of simple button?
export const MenuButton: React.FC<MenuButtonProps> = ({
    onClick,
    disabled = false,
    className = "",
}) => {
    return (
        <button
            className={`inline-flex items-center gap-2 rounded-lg border border-white/15 bg-white/10 px-3 py-2 text-sm text-white hover:bg-white/15 transition-colors ${className}`}
            title="Navigation (coming soon)"
            type="button"
            onClick={onClick}
            disabled={disabled}
        >
            <svg
                width="18"
                height="18"
                viewBox="0 0 24 24"
                className="opacity-80"
                aria-hidden="true"
                fill="none"
            >
                <path
                    d="M4 6h16M4 12h16M4 18h16"
                    stroke="currentColor"
                    strokeWidth="2"
                    strokeLinecap="round"
                />
            </svg>
            <span className="whitespace-nowrap">Menu (soon)</span>
        </button>
    );
};
