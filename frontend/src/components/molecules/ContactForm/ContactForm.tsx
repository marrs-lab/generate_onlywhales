"use client";

import { Input, InputVariant } from "@/components/atoms/Input";
import { ButtonVariant, SimpleButton } from "@/components/atoms/SimpleButton";
import { apiService } from "@/lib/api";
import React, { useState } from "react";

// TODO: interface in types file
export interface FormData {
    name: string;
    email: string;
    subject: string;
    message: string;
}

interface ContactFormProps {
    className?: string;
}

export const ContactForm: React.FC<ContactFormProps> = ({ className = "" }) => {
    const [formData, setFormData] = useState<FormData>({
        name: "",
        email: "",
        subject: "",
        message: "",
    });

    const [errors, setErrors] = useState<Partial<FormData>>({});
    const [isSubmitting, setIsSubmitting] = useState(false);
    const [statusMessage, setStatusMessage] = useState<string | null>(null);
    const [statusVariant, setStatusVariant] = useState<"success" | "error" | null>(null);

    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({ ...prev, [name]: value }));

        if (errors[name as keyof FormData]) {
            setErrors((prev) => ({ ...prev, [name]: "" }));
        }
    };

    const validateForm = (): boolean => {
        const newErrors: Partial<FormData> = {};

        if (!formData.name.trim()) newErrors.name = "Name is required";
        if (!formData.email.trim()) {
            newErrors.email = "Email is required";
        } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
            newErrors.email = "Email is invalid";
        }
        if (!formData.subject.trim()) newErrors.subject = "Subject is required";
        if (!formData.message.trim()) newErrors.message = "Message is required";

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();

        if (!validateForm()) return;

        setIsSubmitting(true);
        setStatusMessage(null);
        setStatusVariant(null);

        try {
            await apiService.submitContact(formData);
            setFormData({ name: "", email: "", subject: "", message: "" });
            setStatusMessage("Thanks for reaching out! We'll respond shortly.");
            setStatusVariant("success");
        } catch (err) {
            console.error(err);
            setStatusMessage(err instanceof Error ? err.message : "Failed to send message.");
            setStatusVariant("error");
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <form onSubmit={handleSubmit} className={`space-y-6 ${className}`}>
            <Input
                variant={InputVariant.SIMPLE}
                label="Your Name"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                placeholder="Please enter your name"
                error={errors.name}
                required
            />

            <Input
                variant={InputVariant.SIMPLE}
                label="Email Address"
                name="email"
                type="email"
                value={formData.email}
                onChange={handleInputChange}
                placeholder="your.email@example.com"
                error={errors.email}
                required
            />

            <Input
                variant={InputVariant.SIMPLE}
                label="Subject"
                name="subject"
                value={formData.subject}
                onChange={handleInputChange}
                placeholder="What's this about?"
                error={errors.subject}
                required
            />

            <Input
                variant={InputVariant.ESSAY}
                label="Your Message"
                name="message"
                value={formData.message}
                onChange={handleInputChange}
                placeholder="Tell us your feedback, ask us about features, or just say hello..."
                error={errors.message}
                multiline
                required
            />

            {statusMessage && (
                <p className={`text-sm ${statusVariant === "success" ? "text-emerald-200" : "text-red-300"}`}>
                    {statusMessage}
                </p>
            )}

            <div className="flex justify-end">
                <SimpleButton type="submit" variant={ButtonVariant.PRIMARY} loading={isSubmitting}>
                    {isSubmitting ? "Sending..." : "Send Message"}
                </SimpleButton>
            </div>
        </form>
    );
};
