import Link from "next/link";

export function Navigation() {
    return (
        <nav className="fixed top-0 left-0 right-0 z-50 bg-ocean-900/60 backdrop-blur-md border-b border-cyan-400/10">
            <div className="container mx-auto px-6 py-4">
                <div className="flex items-center justify-between">
                    {/* Logo */}
                    <Link href="/" className="flex items-center space-x-2">
                        <span className="text-2xl font-bold text-cyan-300 drop-shadow-lg">
                            ecoloop
                        </span>
                    </Link>

                    {/* Navigation Links */}
                    <div className="hidden md:flex items-center space-x-8">
                        <Link
                            href="/tool"
                            className="text-cyan-100 hover:text-cyan-300 transition-colors font-medium drop-shadow"
                        >
                            Tool
                        </Link>
                        <Link
                            href="/about"
                            className="text-cyan-100 hover:text-cyan-300 transition-colors font-medium drop-shadow"
                        >
                            About
                        </Link>
                        <Link
                            href="/contact"
                            className="text-cyan-100 hover:text-cyan-300 transition-colors font-medium drop-shadow"
                        >
                            Contact
                        </Link>
                    </div>

                    {/* Mobile menu button */}
                    <button
                        className="md:hidden text-cyan-100 hover:text-cyan-300 transition-colors"
                        aria-label="Open menu"
                    >
                        <svg
                            className="w-6 h-6"
                            fill="none"
                            stroke="currentColor"
                            viewBox="0 0 24 24"
                        >
                            <path
                                strokeLinecap="round"
                                strokeLinejoin="round"
                                strokeWidth={2}
                                d="M4 6h16M4 12h16M4 18h16"
                            />
                        </svg>
                    </button>
                </div>
            </div>
        </nav>
    );
}
