import { create } from "../vendor/styler/index.js";

const welcome = document.getElementById("welcome");
if (welcome) {
  const heading = { letterSpacing: "normal", lineHeight: 1.25, fontWeight: 600 };
  const desktop = "@media (min-width: 681px)";
  const width = { [desktop]: { width: "70%" } };
  const styles = create({
    portfolio: {
      "&#welcome > #portfolio-greeting": {
        width: "calc(100% - 1.5rem)",
        marginInline: "auto",
        marginBlock: "0.8rem 0.4rem",
        fontFamily: "Parisienne, 'Segoe Script', cursive",
        fontSize: "clamp(2.5rem, 4vw, 3.75rem)",
        fontWeight: 400,
        lineHeight: 1.1,
        letterSpacing: "normal",
        color: "var(--welcome-plum)",
        ...width
      },
      "&#welcome > .welcome-hero": {
        ...width,
        minHeight: 0,
        marginBlock: "0 1rem",
        paddingBlock: "1.25rem",
        paddingInline: "clamp(1rem, 3vw, 2.25rem)",
        gap: "clamp(1rem, 3vw, 2.25rem)"
      },
      "&#welcome .welcome-hero-tesseract": {
        minHeight: 0,
        maxHeight: "clamp(230px, 30vw, 340px)"
      },
      "&#welcome h1": heading,
      "&#welcome h2": heading,
      "&#welcome h3": heading,
      "&#welcome .welcome-hero h1": {
        fontSize: "clamp(1.75rem, 2.6vw, 2.75rem)"
      },
      "&#welcome .welcome-section h2": {
        fontSize: "clamp(1.5rem, 2.1vw, 2.25rem)"
      },
      "&#welcome .welcome-cta h2": {
        fontSize: "clamp(1.5rem, 2.1vw, 2.25rem)"
      },
      "&#welcome .welcome-hero .welcome-lede": {
        lineHeight: "1.65 !important",
        letterSpacing: "normal"
      },
      "&#welcome > .welcome-section": {
        ...width,
        paddingBlock: "1.25rem"
      },
      "&#welcome .welcome-eyebrow": { marginBottom: "0.5rem" },
      "&#welcome .welcome-section-heading > p:last-child": {
        marginTop: "0.65rem",
        lineHeight: 1.65,
        letterSpacing: "normal"
      },
      "&#welcome .work-grid": { marginTop: "1rem" },
      "&#welcome .package-grid": { marginTop: "1rem" },
      "&#welcome .work-card-body p": { lineHeight: 1.65, letterSpacing: "normal" },
      "&#welcome .work-card-body p + p": { marginTop: "0.65rem" },
      "&#welcome .package-card p": { lineHeight: 1.65, letterSpacing: "normal" },
      "&#welcome .work-card-links": { flexWrap: "wrap" },
      "&#welcome > .welcome-cta": {
        ...width,
        marginBlock: "1rem",
        padding: "1.25rem"
      },
      "&#welcome > .welcome-footer": {
        ...width,
        paddingBlock: "1rem"
      }
    }
  });
  welcome.classList.add(...styles.portfolio.split(/\s+/));
}
