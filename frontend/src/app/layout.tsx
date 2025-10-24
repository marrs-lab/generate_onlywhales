import type { Metadata } from "next";
import { Inter, Caveat } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });
const caveat = Caveat({ subsets: ["latin"], weight: ["700"], variable: "--font-caveat" });

export const metadata: Metadata = {
    title: "EcoLoop Identification",
    description: "Explore all our data and options.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
    return (
        <html lang="en">
            <body className={`${inter.className} ${caveat.variable} min-h-screen bg-slate-950`}>
                {children}
            </body>
        </html>
    );
}
