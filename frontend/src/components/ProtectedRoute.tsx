"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { getAuthToken } from "@/lib/auth";

interface ProtectedRouteProps {
    children: React.ReactNode;
    fallback?: React.ReactNode;
}

export function ProtectedRoute({ children, fallback }: ProtectedRouteProps) {
    const [isAuthed, setIsAuthed] = useState(false);
    const [isLoading, setIsLoading] = useState(true);
    const router = useRouter();

    useEffect(() => {
        const checkAuth = () => {
            const token = getAuthToken();
            if (!token) {
                const currentPath = encodeURIComponent(window.location.pathname);
                router.push(`/login?redirect=${currentPath}`);
            } else {
                setIsAuthed(true);
            }
            setIsLoading(false);
        };

        checkAuth();
    }, [router]);

    if (isLoading) {
        return (
            fallback || (
                <div className="flex min-h-screen items-center justify-center bg-slate-950">
                    <div className="text-center text-white">
                        <div className="mb-4 text-2xl">Loading...</div>
                    </div>
                </div>
            )
        );
    }

    return isAuthed ? <>{children}</> : null;
}
