import Footer from "@/components/organisms/PageSections/Footer";
import type { Metadata } from "next";
import { Fraunces, Inter } from "next/font/google";
import localFont from "next/font/local";
import "./globals.css";

const aileron = localFont({
    src: [{ path: "./fonts/Aileron-Bold.woff2" }, { path: "./fonts/Aileron-SemiBold.woff2" }],
    variable: "--font-aileron",
});

const plusquam = localFont({
    src: [{ path: "./fonts/Plusquam Sans Bold.woff2" }],
    variable: "--font-plusquam",
});

const fraunces = Fraunces({ subsets: ["latin"], variable: "--font-fraunces" });

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
    title: {
        default: "ecoLoop",
        template: "ecoLoop | %s",
    },
    description: "Explore all our data and options.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
    return (
        <html lang="en" suppressHydrationWarning>
            <body
                className={`${fraunces.variable} ${aileron.variable} ${plusquam.variable} ${inter.variable} min-h-screen bg-slate-950`}
            >
                {children}
                <Footer />
            </body>
        </html>
    );
}
