import React from "react";

interface ContactHeroProps {
    title?: string;
    subtitle?: string;
    className?: string;
}

export const ContactFormHero: React.FC<ContactHeroProps> = ({
    title = "Get In Touch",
    subtitle = "Have questions about whales or our conservation efforts? We'd love to hear from you!",
    className = "",
}) => {
    return (
        <div className={`text-center mb-12 ${className}`}>
            <h1 className="text-4xl md:text-5xl font-bold text-white mb-4 drop-shadow-lg">
                🐋 {title}
            </h1>
            <p className="text-xl text-white/90 max-w-2xl mx-auto drop-shadow">{subtitle}</p>
        </div>
    );
};
