"use client";

import React, { useState } from "react";
import { Input, InputVariant } from "@/components/atoms/Input";
import { SimpleButton, ButtonVariant } from "@/components/atoms/SimpleButton";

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

    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        const { name, value } = e.target;
        setFormData((prev) => ({ ...prev, [name]: value }));

        // Clear error when user starts typing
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

        try {
            // TODO: implement
            await new Promise((resolve) => setTimeout(resolve, 1000));

            // Reset form on success
            setFormData({ name: "", email: "", subject: "", message: "" });
            alert("Email sent successfully!");
        } catch (e) {
            alert("Failed to send email");
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <form onSubmit={handleSubmit} className={`space-y-6 ${className}`}>
            <Input
                variant={InputVariant.PROMPT}
                label="Your Name"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                placeholder="Enter your full name"
                error={errors.name}
                required
            />

            <Input
                variant={InputVariant.PROMPT}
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
                variant={InputVariant.PROMPT}
                label="Subject"
                name="subject"
                value={formData.subject}
                onChange={handleInputChange}
                placeholder="What's this about?"
                error={errors.subject}
                required
            />

            <Input
                variant={InputVariant.CONTACT}
                label="Your Message"
                name="message"
                value={formData.message}
                onChange={handleInputChange}
                placeholder="Tell us about your whale-related question, sighting, or just say hello..."
                error={errors.message}
                multiline
                required
            />

            <div className="flex justify-end">
                <SimpleButton type="submit" variant={ButtonVariant.PRIMARY} loading={isSubmitting}>
                    {isSubmitting ? "Sending..." : "Send Message"}
                </SimpleButton>
            </div>
        </form>
    );
};
