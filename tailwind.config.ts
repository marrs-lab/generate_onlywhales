import type { Config } from "tailwindcss";

const config: Config = {
    content: [
        "./src/frontend/pages/**/*.{js,ts,jsx,tsx,mdx}",
        "./src/frontend/components/**/*.{js,ts,jsx,tsx,mdx}",
        "./src/frontend/app/**/*.{js,ts,jsx,tsx,mdx}",
    ],
    theme: {
        extend: {
            colors: {
                ocean: {
                    50: "#e6f4f4",
                    100: "#cce9e9",
                    200: "#99d3d3",
                    300: "#66bdbd",
                    400: "#33a7a7",
                    500: "#0d5c6e",
                    600: "#0a4a58",
                    700: "#083842",
                    800: "#05252c",
                    900: "#031316",
                },
            },
            animation: {
                float: "float 20s ease-in-out infinite",
                fadeIn: "fadeIn 1s ease-in",
            },
            keyframes: {
                float: {
                    "0%, 100%": { transform: "translateY(0px)" },
                    "50%": { transform: "translateY(-10px)" },
                },
                fadeIn: {
                    "0%": { opacity: "0", transform: "translateY(20px)" },
                    "100%": { opacity: "1", transform: "translateY(0)" },
                },
            },
        },
    },
    plugins: [],
};

export default config;
