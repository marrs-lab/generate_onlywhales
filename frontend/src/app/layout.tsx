    import type { Metadata } from "next";
import localFont from "next/font/local";
import "./globals.css";


    const aileron = localFont({ 
        src: [{path: './fonts/Aileron-Bold.woff2'}, 
            {path: './fonts/Aileron-SemiBold.woff2'}], variable: "--font-aileron"});

    const plusquam = localFont({ 
        src: [{path: './fonts/Plusquam Sans Bold.woff2'}], variable: "--font-plusquam"});

    export const metadata: Metadata = {
        title: {
            default: "ecoLoop",
            template: "ecoLoop | %s",},
        description: "Explore all our data and options.",
    };

    export default function RootLayout({ children }: { children: React.ReactNode }) {
        return (
            <html lang="en">
                <body className={`${aileron.variable} ${plusquam.variable} min-h-screen bg-slate-950`}>
                    {children}
                </body>
            </html>
        );
    }
