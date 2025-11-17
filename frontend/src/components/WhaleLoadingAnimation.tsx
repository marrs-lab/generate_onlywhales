"use client";

import { motion } from "framer-motion";

export function WhaleLoadingAnimation() {
    return (
        <div className="flex flex-col items-center justify-center gap-4 py-8">
            <div className="relative h-32 w-64">
                {/* Animated whale silhouette that transitions from abstract to detailed */}
                <motion.div
                    className="absolute inset-0 flex items-center justify-center"
                    animate={{
                        opacity: [0.3, 1, 0.3],
                        scale: [0.9, 1.1, 0.9],
                    }}
                    transition={{
                        duration: 2,
                        repeat: Infinity,
                        ease: "easeInOut",
                    }}
                >
                    <svg
                        viewBox="0 0 200 100"
                        className="h-full w-full"
                        fill="none"
                        xmlns="http://www.w3.org/2000/svg"
                    >
                        {/* Whale body - animated with gradient */}
                        <motion.ellipse
                            cx="100"
                            cy="50"
                            rx="60"
                            ry="25"
                            className="fill-cyan-400/40"
                            animate={{
                                rx: [55, 65, 55],
                                ry: [23, 27, 23],
                            }}
                            transition={{
                                duration: 2,
                                repeat: Infinity,
                                ease: "easeInOut",
                            }}
                        />

                        {/* Whale tail */}
                        <motion.path
                            d="M 30 50 Q 20 30, 10 35 Q 15 50, 10 65 Q 20 70, 30 50 Z"
                            className="fill-cyan-300/40"
                            animate={{
                                d: [
                                    "M 30 50 Q 20 30, 10 35 Q 15 50, 10 65 Q 20 70, 30 50 Z",
                                    "M 30 50 Q 20 35, 10 40 Q 15 50, 10 60 Q 20 65, 30 50 Z",
                                    "M 30 50 Q 20 30, 10 35 Q 15 50, 10 65 Q 20 70, 30 50 Z",
                                ],
                            }}
                            transition={{
                                duration: 2,
                                repeat: Infinity,
                                ease: "easeInOut",
                            }}
                        />

                        {/* Whale fin */}
                        <motion.ellipse
                            cx="100"
                            cy="35"
                            rx="8"
                            ry="15"
                            className="fill-cyan-500/40"
                            animate={{
                                cy: [33, 37, 33],
                            }}
                            transition={{
                                duration: 2,
                                repeat: Infinity,
                                ease: "easeInOut",
                            }}
                        />

                        {/* Head/snout */}
                        <motion.ellipse
                            cx="155"
                            cy="50"
                            rx="25"
                            ry="20"
                            className="fill-cyan-400/50"
                            animate={{
                                rx: [23, 27, 23],
                            }}
                            transition={{
                                duration: 2,
                                repeat: Infinity,
                                ease: "easeInOut",
                            }}
                        />

                        {/* Water splash effect */}
                        <motion.circle
                            cx="170"
                            cy="50"
                            r="3"
                            className="fill-cyan-200/60"
                            animate={{
                                r: [2, 5, 2],
                                opacity: [0.3, 0.8, 0.3],
                            }}
                            transition={{
                                duration: 2,
                                repeat: Infinity,
                                ease: "easeInOut",
                            }}
                        />
                    </svg>
                </motion.div>

                {/* Ripple effect */}
                <motion.div
                    className="absolute inset-x-0 bottom-0 flex items-center justify-center"
                    animate={{
                        scaleX: [1, 1.3, 1],
                        opacity: [0.5, 0.2, 0.5],
                    }}
                    transition={{
                        duration: 2,
                        repeat: Infinity,
                        ease: "easeInOut",
                    }}
                >
                    <div className="h-1 w-48 rounded-full bg-gradient-to-r from-transparent via-cyan-400/30 to-transparent" />
                </motion.div>
            </div>

            {/* Loading text */}
            <motion.div
                className="text-center"
                animate={{
                    opacity: [0.5, 1, 0.5],
                }}
                transition={{
                    duration: 1.5,
                    repeat: Infinity,
                    ease: "easeInOut",
                }}
            >
                <p className="text-lg font-semibold text-cyan-300">
                    Generating your whale image...
                </p>
                <p className="text-sm text-white/60">This may take a few moments</p>
            </motion.div>

            {/* Animated dots */}
            <div className="flex gap-2">
                {[0, 1, 2].map((i) => (
                    <motion.div
                        key={i}
                        className="h-2 w-2 rounded-full bg-cyan-400"
                        animate={{
                            scale: [1, 1.5, 1],
                            opacity: [0.3, 1, 0.3],
                        }}
                        transition={{
                            duration: 1.5,
                            repeat: Infinity,
                            delay: i * 0.2,
                            ease: "easeInOut",
                        }}
                    />
                ))}
            </div>
        </div>
    );
}
