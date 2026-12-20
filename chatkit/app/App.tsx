"use client";

import { useCallback } from "react";
import { ChatKitPanel, type FactAction } from "@/components/ChatKitPanel";
import { useColorScheme } from "@/hooks/useColorScheme";
import Image from "next/image";

export default function App() {
  const { scheme, setScheme } = useColorScheme("light");

  const handleWidgetAction = useCallback(async (action: FactAction) => {
    if (process.env.NODE_ENV !== "production") {
      console.info("[ChatKitPanel] widget action", action);
    }
  }, []);

  const handleResponseEnd = useCallback(() => {
    if (process.env.NODE_ENV !== "production") {
      console.debug("[ChatKitPanel] response end");
    }
  }, []);

  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top,#ecfdf5,#f8fafc_65%)] px-4 py-5 text-slate-900">
      <div className="mx-auto flex min-h-[calc(100vh-2.5rem)] max-w-5xl flex-col overflow-hidden rounded-[28px] border border-emerald-100 bg-white shadow-[0_24px_70px_-24px_rgba(21,128,61,0.28)]">
        <header className="flex h-16 items-center gap-3 border-b border-emerald-100 bg-white px-5">
          <Image
            src="/nutrition-logo.svg"
            alt="Nutrition AI Assistant"
            width={40}
            height={40}
            className="h-10 w-10 rounded-xl"
          />
          <div>
            <h1 className="text-base font-semibold tracking-tight text-emerald-950">
              Nutrition AI Assistant
            </h1>
            <p className="text-xs text-emerald-700">
              Calories, meals, and practical nutrition guidance
            </p>
          </div>
        </header>
        <div className="min-h-0 flex-1">
          <ChatKitPanel
            theme={scheme}
            onWidgetAction={handleWidgetAction}
            onResponseEnd={handleResponseEnd}
            onThemeRequest={setScheme}
          />
        </div>
      </div>
    </main>
  );
}
