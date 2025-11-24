import React from "react";
import "./globals.css";

export const metadata = {
  title: "Code Intel Suite",
  description: "Dashboard for code analysis, refactor planning and traces"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
