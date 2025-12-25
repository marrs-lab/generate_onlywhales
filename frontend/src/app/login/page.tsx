"use client";

import { FormEvent, useState, Suspense } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { apiService } from "@/lib/api";
import { clearAuthToken, setAuthToken } from "@/lib/auth";

function LoginForm() {
    const [email, setEmail] = useState("demo@ecoloop.ai");
    const [password, setPassword] = useState("");
    const [loading, setLoading] = useState(false);
    const [message, setMessage] = useState<string | null>(null);
    const [isError, setIsError] = useState(false);
    const router = useRouter();
    const searchParams = useSearchParams();
    const redirectPath = searchParams.get("redirect") || "/";

    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        setLoading(true);
        setMessage(null);
        setIsError(false);

        try {
            const response = await apiService.login({ email, password });
            setAuthToken(response.access_token);
            setMessage("Logged in! Redirecting…");
            setTimeout(() => router.push(redirectPath), 600);
        } catch (error) {
            clearAuthToken();
            setIsError(true);
            setMessage(error instanceof Error ? error.message : "Login failed.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <main className="relative min-h-screen bg-slate-950 text-white">
            <div className="absolute inset-0 -z-10 bg-[radial-gradient(circle_at_top,_rgba(13,148,196,0.35),_transparent_65%)]" />
            <div className="pointer-events-none absolute inset-0 -z-10 bg-gradient-to-b from-slate-900/30 via-slate-950/40 to-slate-950" />

            <NavLinkBar />
            <div className="flex items-center justify-center px-6 py-24">
                <form
                    onSubmit={handleSubmit}
                    className="w-full max-w-md space-y-6 rounded-3xl border border-white/15 bg-white/10 p-8 shadow-xl backdrop-blur"
                >
                    <div>
                        <h1 className="text-3xl font-semibold">Welcome back</h1>
                        <p className="mt-2 text-sm text-white/70">
                            Use the demo credentials or your configured account.
                        </p>
                    </div>

                    <label className="block space-y-2 text-sm">
                        <span>Email address</span>
                        <input
                            type="email"
                            required
                            value={email}
                            onChange={(event) => setEmail(event.target.value)}
                            className="w-full rounded-xl border border-white/20 bg-slate-950/40 px-4 py-3 outline-none focus:border-cyan-200"
                        />
                    </label>

                    <label className="block space-y-2 text-sm">
                        <span>Password</span>
                        <input
                            type="password"
                            required
                            value={password}
                            onChange={(event) => setPassword(event.target.value)}
                            className="w-full rounded-xl border border-white/20 bg-slate-950/40 px-4 py-3 outline-none focus:border-cyan-200"
                        />
                    </label>

                    {message && (
                        <p className={`text-sm ${isError ? "text-red-300" : "text-emerald-200"}`}>
                            {message}
                        </p>
                    )}

                    <button
                        type="submit"
                        disabled={loading}
                        className="w-full rounded-2xl bg-cyan-300 px-6 py-3 text-base font-semibold text-slate-900 transition hover:bg-cyan-200 disabled:cursor-not-allowed disabled:bg-white/30"
                    >
                        {loading ? "Signing in…" : "Sign in"}
                    </button>
                </form>
            </div>
        </main>
    );
}

export default function LoginPage() {
    return (
        <Suspense fallback={<div className="min-h-screen bg-slate-950" />}>
            <LoginForm />
        </Suspense>
    );
}
