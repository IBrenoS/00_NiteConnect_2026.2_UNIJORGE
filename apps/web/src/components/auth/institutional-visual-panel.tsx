"use client";

import Image from "next/image";
import { useEffect, useRef, useState } from "react";

import styles from "./institutional-visual-panel.module.css";

const VIDEO_MEDIA_QUERY = "(min-width: 56rem) and (prefers-reduced-motion: no-preference)";
const VIDEO_SRC = "/videos/nite-connect-login.mp4";

function InstitutionalVisualPanel() {
  const videoRef = useRef<HTMLVideoElement>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    const mediaQuery = window.matchMedia(VIDEO_MEDIA_QUERY);
    const video = videoRef.current;
    if (!video) return;
    let loadTimeout: number | undefined;
    let wasEligible = mediaQuery.matches;

    const updatePlayback = () => {
      window.clearTimeout(loadTimeout);
      const eligible = mediaQuery.matches;
      if (eligible) {
        if (!wasEligible) video.load();
        loadTimeout = window.setTimeout(() => {
          if (video.currentTime < 0.05) setFailed(true);
        }, 10_000);
        void video.play().catch(() => {
          if (mediaQuery.matches) setFailed(true);
        });
      } else {
        video.pause();
        if (wasEligible) video.load();
        setFailed(false);
      }
      wasEligible = eligible;
    };

    mediaQuery.addEventListener("change", updatePlayback);
    updatePlayback();

    return () => {
      window.clearTimeout(loadTimeout);
      mediaQuery.removeEventListener("change", updatePlayback);
    };
  }, []);

  return (
    <div className="hidden min-w-0 min-[56rem]:flex min-[56rem]:min-h-svh" aria-hidden="true">
      <div className={`relative h-full min-h-svh w-full overflow-hidden ${styles.reducedMotionFallback}`}>
        <video
          ref={videoRef}
          aria-hidden="true"
          autoPlay
          muted
          loop
          playsInline
          preload="auto"
          onError={() => {
            if (window.matchMedia(VIDEO_MEDIA_QUERY).matches) setFailed(true);
          }}
          onPlaying={() => setFailed(false)}
          className="absolute inset-0 size-full object-cover object-center"
        >
          <source src={VIDEO_SRC} media={VIDEO_MEDIA_QUERY} type="video/mp4" />
        </video>
        {failed ? (
          <Image
            src="/images/nite-connect-login-visual.png"
            alt=""
            fill
            sizes="61vw"
            unoptimized
            loading="eager"
            className="absolute inset-0 size-full object-cover object-center"
          />
        ) : null}
      </div>
    </div>
  );
}

export { InstitutionalVisualPanel };
