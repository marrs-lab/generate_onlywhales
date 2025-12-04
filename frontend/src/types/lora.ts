export interface LoraModel {
    id: string;
    user_id: string;
    name: string;
    trigger_word: string;
    model_type: "flux" | "sdxl";
    source: "huggingface" | "trained" | "uploaded";
    huggingface_repo_id?: string;
    weights_url?: string;
    replicate_model_version?: string;
    is_active: boolean;
    created_at: string;
    updated_at: string;
}

export interface TrainingJob {
    id: string;
    user_id: string;
    model_name: string;
    trigger_word: string;
    model_type: "flux" | "sdxl";
    status: "pending" | "queued" | "processing" | "succeeded" | "failed" | "cancelled";
    trainer_model: string;
    replicate_training_id?: string;
    input_images_url?: string;
    output_weights_url?: string;
    output_lora_model_id?: string;
    estimated_cost?: number;
    error_message?: string;
    created_at: string;
    started_at?: string;
    completed_at?: string;
}

export interface HFValidationResult {
    is_valid: boolean;
    model_type?: "flux" | "sdxl" | null;
    suggested_name?: string | null;
    suggested_trigger_word?: string | null;
    weights_file?: string | null;
    error_message?: string | null;
}

export interface TrainingCostEstimate {
    flux: number;
    sdxl: number;
}