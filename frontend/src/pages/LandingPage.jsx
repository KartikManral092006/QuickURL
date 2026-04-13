import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { SpiralAnimation } from "@/components/ui/spiral-animation";

export function LandingPage() {
  const [titleVisible, setTitleVisible] = useState(false);
  const [startVisible, setStartVisible] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    const titleTimer = setTimeout(() => setTitleVisible(true), 500);
    const buttonTimer = setTimeout(() => setStartVisible(true), 1900);
    return () => {
      clearTimeout(titleTimer);
      clearTimeout(buttonTimer);
    };
  }, []);

  return (
    <div className="fixed inset-0 h-full w-full overflow-hidden bg-black">
      <div className="absolute inset-0">
        <SpiralAnimation />
      </div>

      <div className="absolute inset-0 z-10 flex items-center justify-center">
        <div className="flex flex-col items-center gap-6 text-center">
          <h1
            className={[
              "font-heading text-5xl font-semibold tracking-[0.08em] text-[#f4f1e8] drop-shadow-[0_8px_24px_rgba(0,0,0,0.45)] sm:text-7xl",
              "transition-all duration-[1800ms] ease-out",
              titleVisible ? "translate-y-0 opacity-100" : "translate-y-3 opacity-0",
            ].join(" ")}
          >
            QuickURL
          </h1>
          <button
            onClick={() => navigate("/app")}
            className={[
              "rounded-full border border-[#f4f1e8]/50 bg-[#f4f1e8]/10 px-8 py-3 text-sm uppercase tracking-[0.24em] text-[#f4f1e8]",
              "transition-all duration-[1200ms] ease-out hover:bg-[#f4f1e8] hover:text-black",
              startVisible ? "translate-y-0 opacity-100" : "translate-y-4 opacity-0",
            ].join(" ")}
          >
            Get Started
          </button>
        </div>
      </div>
    </div>
  );
}
