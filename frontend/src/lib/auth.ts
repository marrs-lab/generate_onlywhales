export const AUTH_TOKEN_KEY = "ecoloop_auth_token";

export function getAuthToken(): string | null {
    if (typeof window === "undefined") {
        return null;
    }
    return window.localStorage.getItem(AUTH_TOKEN_KEY);
}

export function setAuthToken(token: string): void {
    if (typeof window === "undefined") {
        return;
    }
    window.localStorage.setItem(AUTH_TOKEN_KEY, token);
    window.dispatchEvent(new Event("auth-token-changed"));
}

export function clearAuthToken(): void {
    if (typeof window === "undefined") {
        return;
    }
    window.localStorage.removeItem(AUTH_TOKEN_KEY);
    window.dispatchEvent(new Event("auth-token-changed"));
}

export function withAuthHeaders(init?: HeadersInit): HeadersInit {
    const headers = new Headers(init ?? {});
    const token = getAuthToken();
    if (token) {
        headers.set("Authorization", `Bearer ${token}`);
    }
    return headers;
}
