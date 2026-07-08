import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import { SimulationProvider } from "@/hooks/SimulationContext";
import Link from "next/link";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "AI Agent Simulation Lab",
  description: "Shared state multi-agent simulation",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased bg-zinc-950 text-zinc-100`}
    >
      <body className="min-h-full flex flex-col">
        <SimulationProvider>
          <nav className="border-b border-zinc-800 p-4 bg-zinc-900/50 backdrop-blur sticky top-0 z-50">
            <div className="max-w-6xl mx-auto flex justify-between items-center">
              <h1 className="text-xl font-bold text-amber-500 font-mono">AGENT LAB</h1>
              <div className="flex gap-6">
                <Link href="/simulation" className="hover:text-amber-400 transition-colors">Simulation</Link>
                <Link href="/platformer" className="hover:text-amber-400 transition-colors">Platformer</Link>
              </div>
            </div>
          </nav>
          <main className="max-w-6xl mx-auto w-full p-4">
            {children}
          </main>
        </SimulationProvider>
      </body>
    </html>
  );
}
