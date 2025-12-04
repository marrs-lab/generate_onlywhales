// NOTE: API_BASE_URL already includes /api/v1
// All endpoint paths should NOT include /v1 prefix

import { config } from "@/lib/config";
import { withAuthHeaders } from "@/lib/auth";

const API_BASE_URL = config.apiUrl;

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

async function handleJsonResponse<T>(response: Response): Promise<T> {
    if (!response.ok) {
        const detail = await response.json().catch(() => ({}));
        const message = detail.detail || `Request failed (${response.status})`;
        throw new Error(message);
    }
    return response.json() as Promise<T>;
}

export const apiService = {
    async getImagesBySpecies(speciesName: string): Promise<ImagesListForModelOverviewResponse> {
        const encodedName = encodeURIComponent(speciesName);
        const response = await fetch(`${API_BASE_URL}/images/species?species_name=${encodedName}`, {
            headers: withAuthHeaders(),
        });
        return handleJsonResponse(response);
    },

    async submitContact(payload: {
        name: string;
        email: string;
        subject: string;
        message: string;
    }): Promise<{ id: string; created_at: string }> {
        const response = await fetch(`${API_BASE_URL}/contact`, {
            method: "POST",
            headers: withAuthHeaders({ "Content-Type": "application/json" }),
            body: JSON.stringify(payload),
        });
        return handleJsonResponse(response);
    },

    async login(payload: { email: string; password: string }): Promise<{
        access_token: string;
        token_type: string;
        user_id: string;
        email: string;
    }> {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });
        return handleJsonResponse(response);
    },

    async uploadImage(formData: FormData): Promise<{ image_id: string; public_url: string }> {
        const response = await fetch(`${API_BASE_URL}/uploads`, {
            method: "POST",
            headers: withAuthHeaders(),
            body: formData,
        });
        return handleJsonResponse(response);
    },

    // LoRA Model Methods
    async listLoraModels(): Promise<{ models: import("@/types/lora").LoraModel[] }> {
        const response = await fetch(`${API_BASE_URL}/lora/models`, {
            headers: withAuthHeaders(),
        });
        return handleJsonResponse(response);
    },

    async validateHuggingFace(repoId: string): Promise<import("@/types/lora").HFValidationResult> {
        const response = await fetch(`${API_BASE_URL}/lora/models/validate-hf`, {
            method: "POST",
            headers: withAuthHeaders({ "Content-Type": "application/json" }),
            body: JSON.stringify({ hf_repo_id: repoId }),
        });
        return handleJsonResponse(response);
    },

    async importHuggingFace(data: {
        repo_id: string;
        name: string;
        trigger_word: string;
        model_type: "flux" | "sdxl";
    }): Promise<import("@/types/lora").LoraModel> {
        const response = await fetch(`${API_BASE_URL}/lora/models/import-hf`, {
            method: "POST",
            headers: withAuthHeaders({ "Content-Type": "application/json" }),
            body: JSON.stringify({
                hf_repo_id: data.repo_id,
                model_name: data.name,
                trigger_word: data.trigger_word,
                model_type: data.model_type,
            }),
        });
        return handleJsonResponse(response);
    },

    async uploadTrainingImages(files: File[]): Promise<{ urls: string[] }> {
        const formData = new FormData();
        files.forEach((file) => formData.append("files", file));
        const response = await fetch(`${API_BASE_URL}/lora/training/upload-images`, {
            method: "POST",
            headers: withAuthHeaders(),
            body: formData,
        });
        return handleJsonResponse(response);
    },

    async startTraining(data: {
        model_name: string;
        trigger_word: string;
        model_type: "flux" | "sdxl";
        image_urls: string[];
    }): Promise<import("@/types/lora").TrainingJob> {
        const response = await fetch(`${API_BASE_URL}/lora/training/start`, {
            method: "POST",
            headers: withAuthHeaders({ "Content-Type": "application/json" }),
            body: JSON.stringify(data),
        });
        return handleJsonResponse(response);
    },

    async getTrainingJob(jobId: string): Promise<import("@/types/lora").TrainingJob> {
        const response = await fetch(`${API_BASE_URL}/lora/training/${jobId}`, {
            headers: withAuthHeaders(),
        });
        return handleJsonResponse(response);
    },

    async listTrainingJobs(): Promise<{ jobs: import("@/types/lora").TrainingJob[] }> {
        const response = await fetch(`${API_BASE_URL}/lora/training`, {
            headers: withAuthHeaders(),
        });
        return handleJsonResponse(response);
    },

    async cancelTraining(jobId: string): Promise<{ success: boolean }> {
        const response = await fetch(`${API_BASE_URL}/lora/training/${jobId}/cancel`, {
            method: "POST",
            headers: withAuthHeaders(),
        });
        return handleJsonResponse(response);
    },
};
