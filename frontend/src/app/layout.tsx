import type { Metadata, Viewport } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import { ThemeProvider } from "@/components/layout/ThemeProvider";

const geistSans = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });
const geistMono = Geist_Mono({ variable: "--font-geist-mono", subsets: ["latin"] });

const siteUrl = "https://frontend-two-flame-37.vercel.app";

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: "VoxAI — Real-Time AI Voice Agent",
  description:
    "VoxAI is a real-time AI voice agent demo with speech recognition, streaming AI responses, and spoken replies. Built with Next.js and FastAPI.",
  applicationName: "VoxAI Voice Studio",
  keywords: ["AI voice agent", "conversational AI", "voice assistant", "speech recognition", "Next.js", "FastAPI", "Groq", "ElevenLabs"],
  openGraph: {
    type: "website",
    url: siteUrl,
    siteName: "VoxAI Voice Studio",
    title: "VoxAI — Real-Time AI Voice Agent",
    description: "Talk to an AI voice agent in real time. Speech in, intelligent response out, spoken back naturally.",
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "VoxAI voice agent interface" }],
  },
  twitter: {
    card: "summary_large_image",
    title: "VoxAI — Real-Time AI Voice Agent",
    description: "Real-time AI voice agent with speech recognition, streaming responses, and spoken replies.",
    images: ["/og.png"],
  },
  icons: { icon: [{ url: "/favicon.ico", type: "image/x-icon" }] },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#05080f",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`} suppressHydrationWarning>
      <body className="flex min-h-full flex-col font-sans">
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
