import type { NextConfig } from "next";

const nextConfig: NextConfig = {
    output: "standalone",
    images: {
        domains: [
            "a-z-animals.com",
            "i.pinimg.com",
            "d1qf26eatmkhar.cloudfront.net",
            "environment.co",
            "cbartazo.com",
            "c.files.bbci.co.uk",
            "media.istockphoto.com",
            "cdn.britannica.com",
            "defendersofwildlife-360365372.imgix.net",
            "whowhatwhale.wordpress.com",
            "upload.wikimedia.org",
            "www.nps.gov",
            "cdn.mos.cms.futurecdn.net",
            "blog.nwf.org",
            "www.anywhere.com",
        ],
        remotePatterns: [
            {
                protocol: "http",
                hostname: "localhost",
                port: "54321",
                pathname: "/storage/v1/object/**",
            },
            {
                protocol: "http",
                hostname: "127.0.0.1",
                port: "54321",
                pathname: "/storage/v1/object/**",
            },
            {
                protocol: "https",
                hostname: "hfcnopdtbghrmtbdiknr.supabase.co",
                pathname: "/storage/v1/object/**",
            },
            {
                protocol: "https",
                hostname: "replicate.delivery",
                pathname: "/**",
            },
        ],
    },
};

export default nextConfig;
