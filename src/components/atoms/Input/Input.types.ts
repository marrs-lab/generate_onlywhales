export interface InputProps
    extends React.InputHTMLAttributes<HTMLInputElement | HTMLTextAreaElement> {
    variant?: InputVariant;
    label?: string;
    error?: string;
    multiline?: boolean;
}

export enum InputVariant {
    PROMPT = "prompt",
    CONTACT = "contact",
    SIMPLE = "simple",
    ESSAY = "essay",
}
