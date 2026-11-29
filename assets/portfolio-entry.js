import { isRiskLabRoute } from "./portfolio-route.js";

if (isRiskLabRoute(new URLSearchParams(location.search))) {
  document.documentElement.dataset.portfolioRoute = "demo";
  document.getElementById("welcome").hidden = true;
  const loadStyle = href => new Promise((resolve, reject) => {
    const link = document.createElement("link");
    link.rel = "stylesheet"; link.href = href; link.onload = resolve; link.onerror = reject;
    document.head.append(link);
  });
  // Preserve the existing demo implementation; do not load its legacy styles into the portfolio.
  await Promise.all([loadStyle("./assets/risklab-demo-existing.css"), loadStyle("./assets/main-0aHqbMNI.css")]);
  await import("./main-BKiBq_xN.js?v=route2");
} else {
  document.documentElement.dataset.portfolioRoute = "portfolio";
  await import("./ui-runtime-C2Z4G-P4.js");
  try { await import("./portfolio-animation.js?v=2"); } catch (error) { console.warn("Tesseract renderer unavailable", error); }
}
