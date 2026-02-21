import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Pain Point Finder - Uncover Your Prospect's Hidden Pain Points",
  description: "Effortlessly identify potential challenges your prospects face. Turn cold outreach into warm conversations.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased">
        {children}
      </body>
    </html>
  );
}
