// String hash → 32-bit seed
export function cyrb53(value: string, seed = 0): number {
    let h1 = 0xdeadbeef ^ seed;
    let h2 = 0x41c6ce57 ^ seed;

    for (let index = 0; index < value.length; index += 1) {
        const charCode = value.charCodeAt(index);
        h1 = Math.imul(h1 ^ charCode, 2654435761);
        h2 = Math.imul(h2 ^ charCode, 1597334677);
    }

    const hashed1 =
        Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    const hashed2 =
        Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(hashed1 ^ (hashed1 >>> 13), 3266489909);

    h1 = hashed1 >>> 0;
    h2 = hashed2 >>> 0;

    return (h2 & 0x1fffff) * 0x100000000 + h1;
}

// Mulberry32 PRNG (deterministic)
export function mulberry32(seed: number): () => number {
    let state = seed >>> 0;

    return () => {
        state += 0x6d2b79f5;
        let result = Math.imul(state ^ (state >>> 15), 1 | state);
        result ^= result + Math.imul(result ^ (result >>> 7), 61 | result);
        return ((result ^ (result >>> 14)) >>> 0) / 4294967296;
    };
}

export function randInt(rng: () => number, min: number, max: number): number {
    return Math.floor(min + rng() * (max - min + 1));
}

export function pickNSeeded<T>(rng: () => number, values: T[], count: number): T[] {
    const pool = values.slice();

    for (let index = pool.length - 1; index > 0; index -= 1) {
        const randomIndex = Math.floor(rng() * (index + 1));
        [pool[index], pool[randomIndex]] = [pool[randomIndex], pool[index]];
    }

    return pool.slice(0, count);
}
