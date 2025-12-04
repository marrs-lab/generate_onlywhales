"use client";

import { useState, useCallback, useEffect, useRef } from "react";
import { NavLinkBar } from "@/components/organisms/NavLinkBar";
import { ProtectedRoute } from "@/components/ProtectedRoute";
import { apiService } from "@/lib/api";
import type { TrainingJob, HFValidationResult } from "@/types/lora";

type TabType = "import" | "train" | "jobs";

export default function TrainPage() {
    const [activeTab, setActiveTab] = useState<TabType>("import");

    return (
        <ProtectedRoute>
            <div className="min-h-screen w-full bg-slate-950/90 text-white">
                <NavLinkBar />

                <div className="mx-auto max-w-4xl px-4 pt-24 pb-12">
                    <h1 className="mb-6 text-2xl font-bold">Train Custom Models</h1>

                    <div className="mb-6 flex gap-2">
                        {(["import", "train", "jobs"] as TabType[]).map((tab) => (
                            <button
                                key={tab}
                                type="button"
                                onClick={() => setActiveTab(tab)}
                                className={`rounded-lg px-4 py-2 text-sm font-medium transition ${
                                    activeTab === tab
                                        ? "bg-cyan-400/20 text-cyan-300 border border-cyan-300/40"
                                        : "bg-white/10 text-white/70 hover:bg-white/15"
                                }`}
                            >
                                {tab === "import" ? "Import from HuggingFace" : tab === "train" ? "Train New Model" : "My Jobs"}
                            </button>
                        ))}
                    </div>

                    {activeTab === "import" && <HuggingFaceImportForm />}
                    {activeTab === "train" && <TrainingForm />}
                    {activeTab === "jobs" && <TrainingJobsList />}
                </div>
            </div>
        </ProtectedRoute>
    );
}

function HuggingFaceImportForm() {
    const [repoUrl, setRepoUrl] = useState("");
    const [validating, setValidating] = useState(false);
    const [validation, setValidation] = useState<HFValidationResult | null>(null);
    const [name, setName] = useState("");
    const [triggerWord, setTriggerWord] = useState("");
    const [modelType, setModelType] = useState<"flux" | "sdxl">("flux");
    const [importing, setImporting] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [success, setSuccess] = useState(false);

    const extractRepoId = (url: string): string => {
        const match = url.match(/huggingface\.co\/([^/]+\/[^/]+)/);
        return match ? match[1] : url.trim();
    };

    const handleValidate = async () => {
        const repoId = extractRepoId(repoUrl);
        if (!repoId || repoId.length < 3) {
            setError("Please enter a valid HuggingFace repository ID (e.g., user/model-name)");
            return;
        }

        setValidating(true);
        setError(null);
        setValidation(null);

        try {
            const result = await apiService.validateHuggingFace(repoId);
            setValidation(result);
            if (result.is_valid) {
                setName(result.suggested_name || repoId.split("/")[1] || "");
                setTriggerWord(result.suggested_trigger_word || "");
                if (result.model_type) setModelType(result.model_type);
            }
        } catch (e) {
            setError(e instanceof Error ? e.message : "Validation failed");
        } finally {
            setValidating(false);
        }
    };

    const handleImport = async () => {
        const repoId = extractRepoId(repoUrl);
        if (!repoId || !name || !triggerWord) return;

        setImporting(true);
        setError(null);

        try {
            await apiService.importHuggingFace({
                repo_id: repoId,
                name,
                trigger_word: triggerWord,
                model_type: modelType,
            });
            setSuccess(true);
            setRepoUrl("");
            setValidation(null);
            setName("");
            setTriggerWord("");
        } catch (e) {
            setError(e instanceof Error ? e.message : "Import failed");
        } finally {
            setImporting(false);
        }
    };

    return (
        <div className="rounded-2xl border border-white/15 bg-white/5 p-6">
            <h2 className="mb-4 text-lg font-semibold">Import from HuggingFace</h2>

            {success && (
                <div className="mb-4 rounded-lg bg-green-500/20 border border-green-500/40 p-3 text-green-300 text-sm">
                    Model imported successfully!
                </div>
            )}

            {error && (
                <div className="mb-4 rounded-lg bg-red-500/20 border border-red-500/40 p-3 text-red-300 text-sm">
                    {error}
                </div>
            )}

            <div className="space-y-4">
                <div>
                    <label className="mb-1 block text-sm text-white/70">HuggingFace Repository URL or ID</label>
                    <div className="flex gap-2">
                        <input
                            type="text"
                            value={repoUrl}
                            onChange={(e) => setRepoUrl(e.target.value)}
                            placeholder="user/model-name or https://huggingface.co/user/model-name"
                            className="flex-1 rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-white placeholder:text-white/40 outline-none focus:border-cyan-300/50"
                        />
                        <button
                            type="button"
                            onClick={handleValidate}
                            disabled={validating || !repoUrl.trim()}
                            className="rounded-lg bg-white/10 px-4 py-2 text-sm font-medium transition hover:bg-white/15 disabled:opacity-50"
                        >
                            {validating ? "Checking..." : "Validate"}
                        </button>
                    </div>
                </div>

                {validation?.is_valid && (
                    <>
                        <div className="rounded-lg bg-cyan-500/10 border border-cyan-500/30 p-3 text-sm">
                            <span className="text-cyan-300">Valid repository found!</span>
                            {validation.model_type && (
                                <span className="ml-2 text-white/70">Detected type: {validation.model_type.toUpperCase()}</span>
                            )}
                        </div>

                        <div className="grid gap-4 md:grid-cols-2">
                            <div>
                                <label className="mb-1 block text-sm text-white/70">Model Name</label>
                                <input
                                    type="text"
                                    value={name}
                                    onChange={(e) => setName(e.target.value)}
                                    className="w-full rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-white outline-none focus:border-cyan-300/50"
                                />
                            </div>
                            <div>
                                <label className="mb-1 block text-sm text-white/70">Trigger Word</label>
                                <input
                                    type="text"
                                    value={triggerWord}
                                    onChange={(e) => setTriggerWord(e.target.value)}
                                    className="w-full rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-white outline-none focus:border-cyan-300/50"
                                />
                            </div>
                        </div>

                        <div>
                            <label className="mb-1 block text-sm text-white/70">Model Type</label>
                            <div className="flex gap-2">
                                {(["flux", "sdxl"] as const).map((type) => (
                                    <button
                                        key={type}
                                        type="button"
                                        onClick={() => setModelType(type)}
                                        className={`rounded-lg px-4 py-2 text-sm transition ${
                                            modelType === type
                                                ? "bg-cyan-400/20 border border-cyan-300/40"
                                                : "bg-white/10 hover:bg-white/15"
                                        }`}
                                    >
                                        {type.toUpperCase()}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <button
                            type="button"
                            onClick={handleImport}
                            disabled={importing || !name || !triggerWord}
                            className="w-full rounded-lg bg-cyan-500/80 py-3 font-medium text-white transition hover:bg-cyan-500 disabled:opacity-50"
                        >
                            {importing ? "Importing..." : "Import Model"}
                        </button>
                    </>
                )}

                {validation && !validation.is_valid && (
                    <div className="rounded-lg bg-red-500/20 border border-red-500/40 p-3 text-red-300 text-sm">
                        {validation.error_message || "Invalid repository"}
                    </div>
                )}
            </div>
        </div>
    );
}

function TrainingForm() {
    const [modelName, setModelName] = useState("");
    const [triggerWord, setTriggerWord] = useState("");
    const [modelType, setModelType] = useState<"flux" | "sdxl">("flux");
    const [files, setFiles] = useState<File[]>([]);
    const [uploading, setUploading] = useState(false);
    const [training, setTraining] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [success, setSuccess] = useState(false);
    const fileInputRef = useRef<HTMLInputElement>(null);

    const costEstimate = modelType === "flux" ? "~$3.50" : "~$2.00";

    const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const selectedFiles = Array.from(e.target.files || []);
        const imageFiles = selectedFiles.filter((f) => f.type.startsWith("image/"));
        setFiles((prev) => [...prev, ...imageFiles].slice(0, 20));
    };

    const removeFile = (index: number) => {
        setFiles((prev) => prev.filter((_, i) => i !== index));
    };

    const handleDrop = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        const droppedFiles = Array.from(e.dataTransfer.files).filter((f) => f.type.startsWith("image/"));
        setFiles((prev) => [...prev, ...droppedFiles].slice(0, 20));
    }, []);

    const handleSubmit = async () => {
        if (files.length < 10 || !modelName || !triggerWord) return;

        setUploading(true);
        setError(null);

        try {
            const { urls } = await apiService.uploadTrainingImages(files);

            setUploading(false);
            setTraining(true);

            await apiService.startTraining({
                model_name: modelName,
                trigger_word: triggerWord,
                model_type: modelType,
                image_urls: urls,
            });

            setSuccess(true);
            setFiles([]);
            setModelName("");
            setTriggerWord("");
        } catch (e) {
            setError(e instanceof Error ? e.message : "Training failed to start");
        } finally {
            setUploading(false);
            setTraining(false);
        }
    };

    return (
        <div className="rounded-2xl border border-white/15 bg-white/5 p-6">
            <h2 className="mb-4 text-lg font-semibold">Train New Model</h2>

            {success && (
                <div className="mb-4 rounded-lg bg-green-500/20 border border-green-500/40 p-3 text-green-300 text-sm">
                    Training job started! Check the My Jobs tab to monitor progress.
                </div>
            )}

            {error && (
                <div className="mb-4 rounded-lg bg-red-500/20 border border-red-500/40 p-3 text-red-300 text-sm">
                    {error}
                </div>
            )}

            <div className="space-y-4">
                <div className="grid gap-4 md:grid-cols-2">
                    <div>
                        <label className="mb-1 block text-sm text-white/70">Model Name</label>
                        <input
                            type="text"
                            value={modelName}
                            onChange={(e) => setModelName(e.target.value)}
                            placeholder="my-custom-whale"
                            className="w-full rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-white placeholder:text-white/40 outline-none focus:border-cyan-300/50"
                        />
                    </div>
                    <div>
                        <label className="mb-1 block text-sm text-white/70">Trigger Word</label>
                        <input
                            type="text"
                            value={triggerWord}
                            onChange={(e) => setTriggerWord(e.target.value)}
                            placeholder="MYWHALE"
                            className="w-full rounded-lg border border-white/15 bg-white/5 px-3 py-2 text-white placeholder:text-white/40 outline-none focus:border-cyan-300/50"
                        />
                    </div>
                </div>

                <div>
                    <label className="mb-1 block text-sm text-white/70">Model Type</label>
                    <div className="flex gap-2">
                        {(["flux", "sdxl"] as const).map((type) => (
                            <button
                                key={type}
                                type="button"
                                onClick={() => setModelType(type)}
                                className={`rounded-lg px-4 py-2 text-sm transition ${
                                    modelType === type
                                        ? "bg-cyan-400/20 border border-cyan-300/40"
                                        : "bg-white/10 hover:bg-white/15"
                                }`}
                            >
                                {type.toUpperCase()}
                                <span className="ml-2 text-xs text-white/50">
                                    {type === "flux" ? "~$3.50" : "~$2.00"}
                                </span>
                            </button>
                        ))}
                    </div>
                </div>

                <div>
                    <label className="mb-1 block text-sm text-white/70">
                        Training Images ({files.length}/20, min 10)
                    </label>
                    <div
                        onDrop={handleDrop}
                        onDragOver={(e) => e.preventDefault()}
                        onClick={() => fileInputRef.current?.click()}
                        className="cursor-pointer rounded-lg border-2 border-dashed border-white/20 bg-white/5 p-6 text-center transition hover:border-cyan-300/40 hover:bg-white/10"
                    >
                        <input
                            ref={fileInputRef}
                            type="file"
                            multiple
                            accept="image/*"
                            onChange={handleFileChange}
                            className="hidden"
                        />
                        <p className="text-white/70">Drop images here or click to browse</p>
                        <p className="mt-1 text-xs text-white/50">Upload 10-20 high-quality images</p>
                    </div>

                    {files.length > 0 && (
                        <div className="mt-3 grid grid-cols-5 gap-2">
                            {files.map((file, i) => (
                                <div key={i} className="group relative aspect-square">
                                    <img
                                        src={URL.createObjectURL(file)}
                                        alt={`Training image ${i + 1}`}
                                        className="h-full w-full rounded-lg object-cover"
                                    />
                                    <button
                                        type="button"
                                        onClick={(e) => {
                                            e.stopPropagation();
                                            removeFile(i);
                                        }}
                                        className="absolute -right-1 -top-1 rounded-full bg-red-500 p-1 opacity-0 transition group-hover:opacity-100"
                                    >
                                        <svg className="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                                        </svg>
                                    </button>
                                </div>
                            ))}
                        </div>
                    )}
                </div>

                <div className="rounded-lg bg-white/5 p-3 text-sm text-white/70">
                    <strong>Estimated cost:</strong> {costEstimate}
                </div>

                <button
                    type="button"
                    onClick={handleSubmit}
                    disabled={uploading || training || files.length < 10 || !modelName || !triggerWord}
                    className="w-full rounded-lg bg-cyan-500/80 py-3 font-medium text-white transition hover:bg-cyan-500 disabled:opacity-50"
                >
                    {uploading ? "Uploading images..." : training ? "Starting training..." : "Start Training"}
                </button>
            </div>
        </div>
    );
}

function TrainingJobsList() {
    const [jobs, setJobs] = useState<TrainingJob[]>([]);
    const [loading, setLoading] = useState(true);

    const fetchJobs = useCallback(async () => {
        try {
            const { jobs: fetchedJobs } = await apiService.listTrainingJobs();
            setJobs(fetchedJobs);
        } catch {
            // ignore
        } finally {
            setLoading(false);
        }
    }, []);

    useEffect(() => {
        fetchJobs();
        const interval = setInterval(fetchJobs, 10000);
        return () => clearInterval(interval);
    }, [fetchJobs]);

    const handleCancel = async (jobId: string) => {
        try {
            await apiService.cancelTraining(jobId);
            fetchJobs();
        } catch {
            // ignore
        }
    };

    const statusColors: Record<string, string> = {
        pending: "bg-yellow-500/20 text-yellow-300",
        queued: "bg-yellow-500/20 text-yellow-300",
        processing: "bg-blue-500/20 text-blue-300",
        succeeded: "bg-green-500/20 text-green-300",
        failed: "bg-red-500/20 text-red-300",
        cancelled: "bg-gray-500/20 text-gray-300",
    };

    return (
        <div className="rounded-2xl border border-white/15 bg-white/5 p-6">
            <h2 className="mb-4 text-lg font-semibold">Training Jobs</h2>

            {loading && <p className="text-white/50">Loading...</p>}

            {!loading && jobs.length === 0 && (
                <p className="text-white/50">No training jobs yet. Start training a model!</p>
            )}

            {!loading && jobs.length > 0 && (
                <div className="space-y-3">
                    {jobs.map((job) => (
                        <div
                            key={job.id}
                            className="rounded-lg border border-white/10 bg-white/5 p-4"
                        >
                            <div className="flex items-start justify-between">
                                <div>
                                    <div className="flex items-center gap-2">
                                        <span className="font-medium">{job.model_name}</span>
                                        <span className={`rounded px-2 py-0.5 text-xs ${statusColors[job.status] || ""}`}>
                                            {job.status}
                                        </span>
                                        <span className={`rounded px-1.5 py-0.5 text-[10px] uppercase ${
                                            job.model_type === "flux"
                                                ? "bg-purple-500/30 text-purple-200"
                                                : "bg-blue-500/30 text-blue-200"
                                        }`}>
                                            {job.model_type}
                                        </span>
                                    </div>
                                    <div className="mt-1 text-sm text-white/50">
                                        Trigger: {job.trigger_word}
                                    </div>
                                    <div className="mt-1 text-xs text-white/40">
                                        Created: {new Date(job.created_at).toLocaleString()}
                                        {job.completed_at && (
                                            <span className="ml-3">
                                                Completed: {new Date(job.completed_at).toLocaleString()}
                                            </span>
                                        )}
                                    </div>
                                    {job.error_message && (
                                        <div className="mt-2 text-sm text-red-400">
                                            Error: {job.error_message}
                                        </div>
                                    )}
                                </div>

                                {["pending", "queued", "processing"].includes(job.status) && (
                                    <button
                                        type="button"
                                        onClick={() => handleCancel(job.id)}
                                        className="rounded-lg bg-red-500/20 px-3 py-1 text-sm text-red-300 transition hover:bg-red-500/30"
                                    >
                                        Cancel
                                    </button>
                                )}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
