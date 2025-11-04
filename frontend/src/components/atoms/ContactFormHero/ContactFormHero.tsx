import React from "react";

interface ContactHeroProps {
    title?: string;
    subtitle?: string;
    className?: string;
}

export const ContactFormHero: React.FC<ContactHeroProps> = ({
    title = "Get In Touch",
    subtitle = "Have questions about whales, remote sensing, or marine megafauna? We'd love to hear from you!",
    className = "",
}) => {
    return (
        <div className={`text-center mb-12 ${className}`}>
            <h1 className="splash-text drop-shadow-lg">
                🐋 {title}
            </h1>
            <p className="accent-text mx-auto drop-shadow">{subtitle}</p>
        </div>
    );
};
