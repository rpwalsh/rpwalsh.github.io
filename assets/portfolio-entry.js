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
  try {
    await import("./ui-runtime-C2Z4G-P4.js");
    await Promise.all(["ui-card", "ui-stack", "ui-grid", "ui-typography", "ui-button", "ui-link", "ui-dialog"].map(tag => customElements.whenDefined(tag)));
    if (document.fonts) await Promise.race([document.fonts.load("400 1rem Parisienne").catch(() => {}), new Promise(resolve => setTimeout(resolve, 700))]);
    const resumeButton = document.getElementById("resume-button");
    const resumeDialog = document.getElementById("resume-dialog");
    const resumeReader = document.getElementById("resume-reader");
    let resumeInert = [];
    resumeButton?.addEventListener("click", () => {
      if (resumeDialog.open) return;
      resumeInert = [...resumeDialog.parentElement.children].filter(node => node !== resumeDialog && !node.inert);
      for (const node of resumeInert) node.inert = true;
      if (!resumeReader.hasAttribute("src")) resumeReader.src = resumeReader.dataset.src;
      resumeDialog.hidden = false;
      resumeDialog.open = true;
      resumeDialog.shadowRoot?.querySelector("[part=close]")?.focus();
    });
    resumeDialog?.addEventListener("ui-close", () => {
      resumeDialog.hidden = true;
      for (const node of resumeInert) node.inert = false;
      resumeInert = [];
      resumeButton?.focus();
    });
    const { installCaseStudyReader } = await import("./portfolio-case-study.js?v=8");
    installCaseStudyReader();
    const button = document.getElementById("publications-button");
    button?.addEventListener("click", () => {
      void import("./portfolio-publications.js?v=2").then(module => module.openPublications()).catch(error => console.error("Publications unavailable", error));
    });
    document.documentElement.dataset.portfolioReady = "ready";
  } catch (error) {
    document.documentElement.dataset.portfolioReady = "fallback";
    console.error("RiskLab UI unavailable", error);
  }
  try { await import("./portfolio-animation.js?v=2"); } catch (error) { console.warn("Tesseract renderer unavailable", error); }
}
