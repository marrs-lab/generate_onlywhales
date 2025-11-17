const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

export interface ImageForDisplayResponse {
    id: string;
    url: string;
    description: string | null;
    created_at: string;
}

export interface ImagesListForModelOverviewResponse {
    images: ImageForDisplayResponse[];
    total: number;
}

// actual router that maps frontend -> backend needed same for interfaces for responses
export const apiService = {
    async getImagesBySpecies(speciesName: string): Promise<ImagesListForModelOverviewResponse> {
        try {
            const encodedName = encodeURIComponent(speciesName);
            const response = await fetch(
                `${API_BASE_URL}/v1/images/species?species_name=${encodedName}`
            );

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            return data;
        } catch (error) {
            console.error("Error fetching images:", error);
            throw error;
        }
    },

    async login(credentials: {
        email: string;
        password: string;
    }): Promise<{ access_token: string }> {
        try {
            const response = await fetch(`${API_BASE_URL}/v1/auth/login`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(credentials),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            return data;
        } catch (error) {
            console.error("Error during login:", error);
            throw error;
        }
    },
};
