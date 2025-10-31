import { LinkButton, LinkButtonVariant } from "@/components/atoms/LinkButton";
import Image from "next/image";

export default function About() {
    return (
            <main className="relative w-full bg-[var(--color-secondary)] text-[var(--color-text)]">
    
                <div className="relative z-20 flex h-full items-start justify-center px-4 pt-16 md:px-16">
                        <section className="w-full max-w-5xl text-center">
                        <h1 className="drop-shadow-xl">
                            <span className="logo-hand font-bold whitespace-nowrap text-[clamp(1rem,3vw,5rem)]">
                                🐋 Like whales? Us too.
                            </span>
                        </h1>

                        <h2 className= "drop-shadow-xl md:text-2xl">
                            <span className= "w-full max-w-5xl text-center">
                                So this tool is here to help conservation and research through better datasets!
                            </span>
                        </h2>

                        <div className="mt-10 bg-white/10 backdrop-blur-md rounded-2xl p-8 md:p-12 border border-white/20 shadow-2xl">
                            <figure className="mx-auto w-full">
                                <Image src= "/about/steps.png"
                                alt= "Three-step graphic for using the tool: step one to pick a species, step two to add tags/prompts, step three to generate"
                                width= {1600}
                                height= {700}
                                className= "mx-auto h-auto w-full max-w-[960px] object-contain rounded-xl"/>
                            </figure>
                        </div>
                
                        <div className="mt-10">
                            <LinkButton href="/tool" variant={LinkButtonVariant.HIGHLIGHT}>
                                Get started now!
                            </LinkButton>
                            </div>
                        </section>
                    </div>
            </main>
        );
    }