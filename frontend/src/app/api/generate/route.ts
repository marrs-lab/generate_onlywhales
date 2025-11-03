import { HfInference } from "@huggingface/inference";
import { NextRequest, NextResponse } from "next/server";

export const runtime = "nodejs";
export const maxDuration = 60;

const hfToken = process.env.HF_TOKEN;

type BlobLike = {
    arrayBuffer: () => Promise<ArrayBuffer>;
    type?: string;
};

type TextToImageResponse = BlobLike | Uint8Array | string;

type NormalizedImage = {
    buffer: ArrayBufferLike;
    mimeType: string;
};

async function normalizeToArrayBuffer(result: TextToImageResponse): Promise<NormalizedImage> {
    if (typeof result === "string") {
        const buffer = Buffer.from(result, "base64");
        return {
            buffer: buffer.buffer.slice(buffer.byteOffset, buffer.byteOffset + buffer.byteLength),
            mimeType: "image/png",
        };
    }

    if (result instanceof Uint8Array) {
        return {
            buffer: result.buffer.slice(result.byteOffset, result.byteOffset + result.byteLength),
            mimeType: "image/png",
        };
    }

    if (typeof result === "object" && result !== null && typeof result.arrayBuffer === "function") {
        const blob = result as BlobLike;
        const buffer = await blob.arrayBuffer();
        return {
            buffer,
            mimeType: blob.type ?? "image/png",
        };
    }

    throw new Error("Unsupported image return type from inference API.");
}

export async function POST(request: NextRequest) {
    try {
        const body = (await request.json()) as { prompt?: string };
        const rawPrompt = body.prompt?.trim() ?? "";

        if (!rawPrompt) {
            return NextResponse.json({ error: "Prompt is required" }, { status: 400 });
        }

        if (!hfToken) {
            return NextResponse.json({ error: "Missing Hugging Face token" }, { status: 500 });
        }

        const inferenceClient = new HfInference(hfToken);
        const enhancedPrompt = `Image of a whale in the ocean, high quality, detailed, realistic, ${rawPrompt}`;

        const result = await inferenceClient.textToImage({
            model: "stabilityai/stable-diffusion-xl-base-1.0",
            inputs: enhancedPrompt,
            parameters: { num_inference_steps: 30, guidance_scale: 7.5 },
        });

        const { buffer, mimeType } = await normalizeToArrayBuffer(result as TextToImageResponse);
        const imageBase64 = Buffer.from(buffer).toString("base64");

        return NextResponse.json({ imageBase64, mimeType, note: "Using base SDXL model" });
    } catch (error: unknown) {
        const message = error instanceof Error ? error.message : String(error);
        return NextResponse.json({ error: message }, { status: 500 });
    }
}
