// Portfolio styles. Output is compiled by the vendored RiskLab Styler.
import { createServerStyleCollector } from "../vendor/styler/server.js";

export const portfolioStyles = {
  "arcShelf": {
    "color": "#f3eddf",
    "borderTop": "1px solid rgba(226,188,102,.45)",
    "paddingBlock": "clamp(1.3rem,2.4vw,2rem)",
    "scrollMarginTop": "1rem",
    "& h2": {"margin": "0", "fontFamily": "Georgia, serif", "fontWeight": 500, "fontSize": "clamp(2rem,4vw,3.25rem)", "lineHeight": 1.1, "color": "#e2bc66"},
    "& p": {"margin": ".55rem 0 1.4rem", "lineHeight": 1.55, "color": "#e5ddc9"},
    "& ul": {"display": "grid", "gridTemplateColumns": "repeat(4,minmax(0,1fr))", "gap": "clamp(.85rem,2vw,2.2rem)", "listStyle": "none", "margin": 0, "padding": 0},
    "& li": {"minWidth": 0},
    "& a": {"display": "flex", "flexDirection": "column", "height": "100%", "textDecoration": "none", "color": "inherit"},
    "& img": {"width": "100%", "height": "auto", "aspectRatio": "11 / 17", "objectFit": "contain", "display": "block", "borderRadius": "3px", "background": "#080b0c", "outline": "1px solid rgba(236,222,184,.24)"},
    "& strong": {"display": "block", "fontSize": "clamp(.98rem,1.5vw,1.24rem)", "lineHeight": 1.3, "margin": ".7rem 0 .25rem"},
    "& a > span": {"color": "#e2bc66", "fontWeight": 600, "fontSize": ".86rem", "marginTop": "auto"},
    "& a:hover strong": {"textDecoration": "underline"},
    "& a:focus-visible": {"outline": "3px solid #e2bc66", "outlineOffset": "4px"},
    "@media (max-width: 720px)": {"& ul": {"gridTemplateColumns": "repeat(2,minmax(0,1fr))", "rowGap": "1.4rem"}}
  },
  "aboutPanel": {
    "display": "block",
    "minWidth": 0,
    "background": "linear-gradient(155deg, rgba(255,255,255,.095), rgba(255,255,255,.018) 46%, rgba(255,255,255,.045))",
    "backdropFilter": "blur(24px) saturate(140%)",
    "WebkitBackdropFilter": "blur(24px) saturate(140%)",
    "border": "1px solid rgba(236, 222, 184, 0.15)",
    "borderRadius": "0.85rem",
    "boxShadow": "none",
    "marginBlock": "0",
    "padding": "clamp(1rem,2vw,1.6rem)"
  },
  "aboutProse": {
    "display": "flow-root",
    "minWidth": 0,
    "& > ui-typography + ui-typography": {"marginTop": "1.1rem"}
  },
  "aboutPortrait": {
    "display": "block",
    "float": "left",
    "width": "clamp(8rem, 16vw, 12rem)",
    "height": "auto",
    "margin": "0.35rem 1.4rem 0.35rem 0",
    "borderRadius": "0.3rem",
    "@media (max-width: 520px)": {
      "width": "7rem",
      "marginRight": "1rem",
      "marginBottom": "0.4rem"
    }
  },
  "aboutHeading": {
    "display": "block",
    "fontFamily": "Parisienne, 'Segoe Script', cursive",
    "--_size": "clamp(3rem,5vw,5rem)",
    "--_line": 1.15,
    "--_color": "#e2bc66",
    "--_weight": 400,
    "fontWeight": 400,
    "lineHeight": 1.15
  },
  "aboutBody": {
    "display": "block",
    "fontFamily": "Georgia, Cambria, serif",
    "fontStyle": "normal",
    "textWrap": "pretty",
    "--_size": "clamp(1.2rem,1.65vw,1.5rem)",
    "--_line": 1.65,
    "--_color": "#eadfc8",
    "--_weight": 400,
    "fontWeight": 400,
    "overflowWrap": "anywhere"
  },
  "glassText": {
    "display": "block",
    "minWidth": 0,
    "background": "linear-gradient(155deg, rgba(255,255,255,.095), rgba(255,255,255,.018) 46%, rgba(255,255,255,.045))",
    "backdropFilter": "blur(24px) saturate(140%)",
    "WebkitBackdropFilter": "blur(24px) saturate(140%)",
    "border": "1px solid rgba(255,255,255,.18)",
    "borderTopColor": "rgba(255,255,255,.34)",
    "borderRadius": "1.5rem",
    "boxShadow": "0 24px 64px -24px rgba(0,0,0,.55)",
    "padding": "clamp(.85rem,1.6vw,1.3rem)"
  },
  "heroWhiteText": {
    "--_color": "#ffffff !important",
    "color": "#ffffff !important"
  },
  "risklabIvoryHeading": {
    "--_color": "#eadfc8 !important",
    "color": "#eadfc8 !important"
  },
  "risklabWhiteText": {
    "--_color": "#ffffff !important",
    "color": "#ffffff !important"
  },
  "contactSpacing": {
    "paddingBlock": "clamp(1rem,1.7vw,1.5rem) !important",
    "paddingInline": "clamp(1rem,1.7vw,1.5rem)"
  },
  "actionRed": {
    "--portfolio-action-accent": "#ed7166",
    "--portfolio-action-rgb": "237,113,102"
  },
  "actionGreen": {
    "--portfolio-action-accent": "#85bc7a",
    "--portfolio-action-rgb": "133,188,122"
  },
  "actionGold": {
    "--portfolio-action-accent": "#e2bc66",
    "--portfolio-action-rgb": "226,188,102"
  },
  "root": {
    "&[data-case-study-open]": {
      "overflow": "hidden"
    },
    "&[data-portfolio-route=portfolio]": {
      "background": "#0b0c09",
      "color": "#eadfc8"
    },
    "&[data-portfolio-route=portfolio] body": {
      "margin": 0,
      "minHeight": "100vh",
      "background": "radial-gradient(ellipse at 8% 0%, rgba(152,38,28,.23), transparent 35rem), radial-gradient(ellipse at 94% 12%, rgba(57,100,44,.20), transparent 38rem), #0b0c09",
      "color": "#eadfc8",
      "fontFamily": "'Inter', 'Segoe UI', sans-serif"
    },
    "&[data-portfolio-route=portfolio] #risklab-app": {
      "display": "none !important"
    },
    "&[data-portfolio-route=demo] #welcome": {
      "display": "none !important"
    },
    "& #risklab-app[hidden]": {
      "display": "none !important"
    },
    "&[data-portfolio-ready=pending] #welcome": {
      "visibility": "hidden"
    }
  },
  "page": {
    "display": "flex",
    "flexDirection": "column",
    "gap": "clamp(1.25rem,2vw,1.75rem)",
    "boxSizing": "border-box",
    "width": "calc(100% - 2rem)",
    "marginInline": "auto",
    "paddingBlock": "clamp(2rem,4vw,4rem) 1.5rem",
    "fontFamily": "'Inter', 'Segoe UI', sans-serif",
    "color": "#eadfc8",
    "minWidth": 0,
    "--ui-font-family": "'Inter', 'Segoe UI', sans-serif",
    "--ui-color-surface": "#181914",
    "--ui-color-surface-variant": "#22241d",
    "--ui-color-text": "#eadfc8",
    "--ui-color-text-secondary": "#c5bda8",
    "--ui-color-text-inverse": "#0b0c09",
    "--ui-color-primary": "#ed7166",
    "--ui-color-primary-hover": "#ff9689",
    "--ui-color-primary-subtle": "rgba(237,113,102,.10)",
    "--ui-color-secondary": "#85bc7a",
    "--ui-color-neutral": "#c5bda8",
    "--ui-color-border": "rgba(236, 222, 184, 0.15)",
    "--ui-color-border-strong": "rgba(236,222,184,.26)",
    "--ui-radius-lg": "0.65rem",
    "--ui-radius-md": "0.4rem",
    "--ui-space-4": "0.875rem",
    "@media (min-width: 1024px)": {
      "width": "70%"
    },
    "& *": {
      "boxSizing": "border-box"
    },
    "& :focus-visible": {
      "outline": "2px solid #85bc7a",
      "outlineOffset": 3
    },
    "& [hidden]": {
      "display": "none !important"
    },
    "& ui-typography:not(:defined)": {
      "display": "block",
      "fontSize": "var(--_size, 1rem)",
      "lineHeight": "var(--_line, 1.5)",
      "color": "var(--_color, inherit)"
    },
    "& ui-stack:not(:defined)": {
      "display": "flex",
      "flexDirection": "column",
      "gap": "0.5rem"
    },
    "& ui-stack[direction=row]:not(:defined)": {
      "flexDirection": "row",
      "flexWrap": "wrap"
    },
    "& ui-card:not(:defined)": {
      "display": "block",
      "border": "1px solid var(--ui-color-border)",
      "borderRadius": "0.65rem",
      "padding": "0.9rem"
    }
  },
  "greeting": {
    "display": "block",
    "margin": "0",
    "fontFamily": "Parisienne, 'Segoe Script', cursive",
    "--_size": "clamp(3.5rem,6.2vw,7.25rem)",
    "--_line": 1.12,
    "--_color": "#e2bc66",
    "--_weight": 400,
    "fontWeight": 400,
    "lineHeight": 1.12,
    "letterSpacing": "normal"
  },
  "section": {
    "display": "block",
    "minWidth": 0,
    "paddingBlock": "0",
    "containerType": "inline-size"
  },
  "hero": {
    "display": "block",
    "minWidth": 0,
    "marginBlockEnd": "0",
    "containerType": "inline-size",
    "&::part(card)": {
      "background": "linear-gradient(125deg, #382019, #201e17 56%, #192a19)",
      "border": "1px solid rgba(236, 222, 184, 0.15)",
      "borderRadius": "0.85rem",
      "boxShadow": "none"
    },
    "&::part(header)": {
      "display": "none"
    },
    "&::part(footer)": {
      "display": "none"
    },
    "&::part(body)": {
      "padding": "clamp(1rem,2vw,1.6rem)"
    }
  },
  "heroGrid": {
    "display": "block",
    "minWidth": 0,
    "&::part(grid)": {
      "gridTemplateColumns": "minmax(0,1.22fr) minmax(0,.78fr) !important",
      "alignItems": "center",
      "gap": "clamp(1rem,2.2vw,1.8rem) !important"
    },
    "@container (max-width: 650px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      },
      "&:not(:defined)": {
        "gridTemplateColumns": "minmax(0,1fr)"
      }
    },
    "&:not(:defined)": {
      "display": "grid",
      "gridTemplateColumns": "minmax(0,1.22fr) minmax(0,.78fr)",
      "gap": "1rem",
      "alignItems": "center"
    }
  },
  "stack": {
    "display": "block",
    "minWidth": 0,
    "&::part(stack)": {
      "width": "100%",
      "minWidth": 0
    }
  },
  "h1": {
    "--_color": "#ffffff",
    "color": "#ffffff",
    "display": "block",
    "--_size": "clamp(1.45rem,2vw,1.9rem)",
    "--_line": 1.28,
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "h2": {
    "--_color": "#ffffff",
    "color": "#ffffff",
    "display": "block",
    "--_size": "1.5rem",
    "--_line": 1.3,
    "letterSpacing": "normal"
  },
  "h3": {
    "--_color": "#ffffff",
    "color": "#ffffff",
    "display": "block",
    "--_size": "1.2rem",
    "--_line": 1.35,
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "body": {
    "display": "block",
    "--_size": "1rem",
    "--_line": 1.6,
    "--_color": "#eadfc8",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "muted": {
    "display": "block",
    "--_size": "1rem",
    "--_line": 1.55,
    "--_color": "#c5bda8",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "caption": {
    "display": "block",
    "--_size": "0.9rem",
    "--_line": 1.45,
    "--_color": "#c5bda8",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "category": {
    "display": "block",
    "--_size": "0.75rem",
    "--_line": 1.4,
    "--_color": "#85bc7a",
    "letterSpacing": "normal"
  },
  "tags": {
    "display": "block",
    "--_size": "0.76rem",
    "--_line": 1.5,
    "--_color": "#c5bda8",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "row": {
    "display": "block",
    "minWidth": 0,
    "&::part(stack)": {
      "width": "100%",
      "minWidth": 0,
      "alignItems": "center",
      "flexWrap": "wrap"
    }
  },
  "link": {
    "display": "inline-flex",
    "alignItems": "center",
    "fontSize": "0.95rem",
    "fontWeight": 550,
    "lineHeight": 1.55,
    "color": "#ed7166",
    "&:focus-within": {
      "outline": "2px solid #85bc7a",
      "outlineOffset": 3,
      "borderRadius": 2
    }
  },
  "icon": {
    "width": "1em",
    "height": "1em",
    "verticalAlign": "-0.16em",
    "marginInlineEnd": "0.35em",
    "fill": "none",
    "stroke": "currentColor",
    "strokeWidth": 1.8,
    "strokeLinecap": "round",
    "strokeLinejoin": "round"
  },
  "animation": {
    "display": "block",
    "position": "relative",
    "minWidth": 0,
    "height": "clamp(235px,17vw,270px)",
    "&::part(box)": {
      "width": "100%",
      "height": "100%",
      "position": "relative"
    },
    "@container (max-width: 650px)": {
      "height": "clamp(220px,52vw,285px)"
    }
  },
  "canvas": {
    "display": "block",
    "width": "100%",
    "height": "100%"
  },
  "projects": {
    "display": "block",
    "minWidth": 0,
    "marginBlockStart": "1.25rem",
    "&::part(grid)": {
      "alignItems": "stretch",
      "gap": "clamp(1rem,1.5vw,1.5rem) !important",
      "gridTemplateColumns": "repeat(2,minmax(0,1fr)) !important"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      },
      "&:not(:defined)": {
        "gridTemplateColumns": "minmax(0,1fr)"
      }
    },
    "&:not(:defined)": {
      "display": "grid",
      "gridTemplateColumns": "repeat(2,minmax(0,1fr))",
      "gap": "14px"
    }
  },
  "card": {
    "display": "block",
    "minWidth": 0,
    "&::part(card)": {
      "border": "1px solid rgba(236, 222, 184, 0.15)",
      "borderRadius": "0.65rem",
      "boxShadow": "none",
      "background": "#181914",
      "height": "100%",
      "display": "flex",
      "flexDirection": "column"
    },
    "&::part(header)": {
      "display": "none"
    },
    "&::part(footer)": {
      "display": "none"
    },
    "&::part(body)": {
      "padding": 0,
      "minWidth": 0,
      "flex": "1 1 auto",
      "display": "flex",
      "flexDirection": "column",
      "minHeight": 0
    },
    "height": "100%"
  },
  "lead": {
    "gridColumn": "1 / -1"
  },
  "media": {
    "display": "block",
    "minWidth": 0,
    "background": "#0c0d0b",
    "borderBottom": "1px solid rgba(236, 222, 184, 0.15)",
    "flexShrink": 0
  },
  "mediaGrid": {
    "display": "block",
    "minWidth": 0,
    "background": "#0c0d0b",
    "borderBottom": "1px solid rgba(236, 222, 184, 0.15)",
    "&::part(grid)": {
      "gridTemplateColumns": "repeat(2,minmax(0,1fr)) !important",
      "gap": "1px !important"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    },
    "flexShrink": 0
  },
  "showcaseLink": {
    "display": "block",
    "minWidth": 0,
    "color": "inherit"
  },
  "showcaseImage": {
    "display": "block",
    "width": "100%",
    "height": "auto"
  },
  "screenshot": {
    "display": "block",
    "width": "100%",
    "height": "auto",
    "objectFit": "contain",
    "aspectRatio": "16/10"
  },
  "copy": {
    "display": "flex",
    "minWidth": 0,
    "padding": "clamp(1rem,1.7vw,1.5rem)",
    "&::part(stack)": {
      "width": "100%",
      "minWidth": 0,
      "flex": "1 1 auto",
      "flexDirection": "column"
    },
    "flex": "1 1 auto"
  },
  "packages": {
    "display": "block",
    "marginBlockStart": "0.85rem",
    "&::part(grid)": {
      "gridTemplateColumns": "repeat(4,minmax(0,1fr)) !important",
      "alignItems": "stretch"
    },
    "@container (max-width: 900px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "repeat(2,minmax(0,1fr)) !important"
      }
    },
    "@container (max-width: 440px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    }
  },
  "package": {
    "display": "block",
    "minWidth": 0,
    "&::part(card)": {
      "height": "100%",
      "border": "1px solid rgba(236, 222, 184, 0.15)",
      "borderRadius": "0.55rem",
      "boxShadow": "none",
      "background": "#181914"
    },
    "&::part(header)": {
      "display": "none"
    },
    "&::part(footer)": {
      "display": "none"
    },
    "&::part(body)": {
      "padding": "0.9rem",
      "height": "100%"
    }
  },
  "more": {
    "display": "block",
    "marginBlockStart": "0.85rem",
    "&::part(grid)": {
      "gridTemplateColumns": "repeat(3,minmax(0,1fr)) !important"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    }
  },
  "footer": {
    "display": "block",
    "paddingBlock": "0 0.25rem",
    "&::part(stack)": {
      "width": "100%",
      "flexWrap": "wrap",
      "alignItems": "center",
      "justifyContent": "space-between"
    }
  },
  "divider": {
    "marginBlockStart": "1.25rem",
    "paddingBlockStart": "0.85rem",
    "borderTop": "1px solid rgba(236, 222, 184, 0.15)"
  },
  "resumeAction": {
    "display": "inline-flex",
    "alignItems": "center",
    "justifyContent": "center",
    "boxSizing": "border-box",
    "width": "100%",
    "minHeight": "42px",
    "background": "rgba(var(--portfolio-action-rgb),.035)",
    "border": "1px solid var(--portfolio-action-accent)",
    "borderRadius": "0.4rem",
    "padding": "0.55rem 0.8rem",
    "color": "#ffffff",
    "fontSize": "0.95rem",
    "fontWeight": 600,
    "lineHeight": 1.2,
    "textAlign": "center",
    "whiteSpace": "nowrap",
    "boxShadow": "0 0 0 rgba(var(--portfolio-action-rgb),0)",
    "transition": "background 220ms ease, box-shadow 220ms ease, transform 220ms ease, border-color 220ms ease",
    "&:hover": {
      "background": "rgba(var(--portfolio-action-rgb),.15)",
      "boxShadow": "0 0 18px rgba(var(--portfolio-action-rgb),.24), inset 0 0 12px rgba(var(--portfolio-action-rgb),.07)",
      "transform": "translateY(-2px)"
    },
    "&:active": {
      "transform": "translateY(0) scale(.98)",
      "background": "rgba(var(--portfolio-action-rgb),.22)"
    }
  },
  "cardFooter": {
    "display": "block",
    "marginBlockStart": "auto",
    "paddingBlockStart": "0.6rem",
    "minWidth": 0,
    "&::part(stack)": {
      "width": "100%",
      "minWidth": 0
    }
  },
  "heroActions": {
    "display": "block",
    "minWidth": 0,
    "&::part(stack)": {
      "width": "100%",
      "alignItems": "stretch",
      "flexWrap": "wrap"
    },
    "& :focus-visible": {
      "outline": "none !important"
    }
  },
  "heroActionLink": {
    "display": "block",
    "flex": "1 1 7.5rem",
    "minWidth": 0,
    "&:hover": {
      "opacity": 1,
      "& span": {
        "background": "rgba(var(--portfolio-action-rgb),.15)",
        "boxShadow": "0 0 18px rgba(var(--portfolio-action-rgb),.24), inset 0 0 12px rgba(var(--portfolio-action-rgb),.07)",
        "transform": "translateY(-2px)"
      }
    },
    "&:focus-within": {
      "outline": "none !important",
      "& span": {
        "outline": "none !important",
        "boxShadow": "inset 0 0 0 1px var(--portfolio-action-accent), 0 0 12px rgba(var(--portfolio-action-rgb),.28)"
      }
    },
    "&:active": {
      "& span": {
        "transform": "translateY(0) scale(.98)",
        "background": "rgba(var(--portfolio-action-rgb),.22)"
      }
    },
    "&::part(link):focus-visible": {
      "outline": "none !important",
      "boxShadow": "none !important"
    },
    "&:focus-visible": {
      "outline": "none !important"
    }
  },
  "heroButton": {
    "display": "flex",
    "flex": "1 1 7.5rem",
    "minWidth": 0,
    "&::part(button)": {
      "display": "inline-flex",
      "alignItems": "center",
      "justifyContent": "center",
      "boxSizing": "border-box",
      "width": "100%",
      "minHeight": "42px",
      "background": "rgba(var(--portfolio-action-rgb),.035)",
      "border": "1px solid var(--portfolio-action-accent)",
      "borderRadius": "0.4rem",
      "padding": "0.55rem 0.8rem",
      "color": "#ffffff",
      "fontSize": "0.95rem",
      "fontWeight": 600,
      "lineHeight": 1.2,
      "textAlign": "center",
      "whiteSpace": "nowrap",
      "boxShadow": "0 0 0 rgba(var(--portfolio-action-rgb),0)",
      "transition": "background 220ms ease, box-shadow 220ms ease, transform 220ms ease, border-color 220ms ease"
    },
    "&::part(button):hover": {
      "background": "rgba(var(--portfolio-action-rgb),.15)",
      "boxShadow": "0 0 18px rgba(var(--portfolio-action-rgb),.24), inset 0 0 12px rgba(var(--portfolio-action-rgb),.07)",
      "transform": "translateY(-2px)"
    },
    "&::part(button):active": {
      "transform": "translateY(0) scale(.98)",
      "background": "rgba(var(--portfolio-action-rgb),.22)"
    },
    "&::part(button):focus-visible": {
      "outline": "none !important",
      "boxShadow": "inset 0 0 0 1px var(--portfolio-action-accent), 0 0 12px rgba(var(--portfolio-action-rgb),.28)"
    },
    "&:focus-visible": {
      "outline": "none !important"
    },
    "&:focus-within": {
      "outline": "none !important",
      "&::part(button)": {
        "outline": "none !important",
        "boxShadow": "inset 0 0 0 1px var(--portfolio-action-accent), 0 0 12px rgba(var(--portfolio-action-rgb),.28)"
      }
    }
  },
  "resumeDialog": {
    "--ui-color-surface": "#181914",
    "&::part(dialog)": {
      "width": "min(94vw, 1050px) !important",
      "maxHeight": "94dvh",
      "border": "1px solid rgba(236,222,184,.26)",
      "color": "#eadfc8"
    },
    "&::part(header)": {
      "background": "#181914",
      "padding": "0.75rem 1rem"
    },
    "&::part(body)": {
      "padding": "0.75rem",
      "minHeight": 0
    },
    "&::part(footer)": {
      "display": "none"
    }
  },
  "resumeReader": {
    "display": "block",
    "width": "100%",
    "height": "min(73dvh, 1000px)",
    "minHeight": "240px",
    "border": "0",
    "borderRadius": "0.35rem",
    "background": "#22241d"
  },
  "caseStudyDialog": {
    "--ui-color-surface": "#181914",
    "&::part(dialog)": {
      "width": "min(96vw, 1320px) !important",
      "height": "96dvh",
      "maxHeight": "96dvh",
      "overflow": "hidden",
      "border": "1px solid rgba(236,222,184,.26)",
      "color": "#eadfc8"
    },
    "&::part(header)": {
      "background": "#181914",
      "padding": ".75rem 1rem",
      "flexShrink": 0,
      "gap": "1rem"
    },
    "&::part(close)": {
      "color": "#ffffff",
      "minWidth": "2rem",
      "minHeight": "2rem",
      "display": "grid",
      "placeItems": "center"
    },
    "&::part(close):focus-visible": {
      "outline": "2px solid #85bc7a",
      "outlineOffset": "2px"
    },
    "&::part(body)": {
      "display": "flex",
      "flexDirection": "column",
      "padding": ".75rem",
      "minHeight": 0
    },
    "&::part(footer)": {
      "display": "none"
    },
    "@media (max-width: 600px)": {
      "&::part(dialog)": {
        "width": "100vw !important",
        "height": "100dvh",
        "maxHeight": "100dvh",
        "borderRadius": 0,
        "border": 0
      },
      "&::part(body)": {
        "padding": ".5rem"
      }
    }
  },
  "caseStudyTitle": {
    "display": "block",
    "--_size": "clamp(1.125rem, 2vw, 1.5rem)",
    "--_line": 1.3,
    "--_color": "#ffffff",
    "fontWeight": 600
  },
  "caseStudyContent": {
    "display": "flex",
    "flex": "1 1 auto",
    "minHeight": 0,
    "&::part(stack)": {
      "width": "100%",
      "height": "100%",
      "minHeight": 0
    }
  },
  "caseStudyActions": {
    "display": "block",
    "flexShrink": 0,
    "&::part(stack)": {
      "alignItems": "center"
    }
  },
  "caseStudyReader": {
    "display": "block",
    "width": "100%",
    "flex": "1 1 auto",
    "minHeight": 0,
    "border": 0,
    "borderRadius": ".25rem",
    "background": "#e8e6e2"
  },
  "deepButton": {
    "display": "inline-flex",
    "flexShrink": 0,
    "alignItems": "center",
    "color": "#ffffff",
    "fontSize": ".95rem",
    "fontWeight": 550,
    "lineHeight": 1.55,
    "&::part(button)": {
      "appearance": "none",
      "border": "0 !important",
      "background": "transparent !important",
      "boxShadow": "none !important",
      "color": "#ffffff !important",
      "padding": "0 !important",
      "minHeight": "0 !important",
      "height": "auto",
      "font": "inherit",
      "textDecoration": "underline",
      "textUnderlineOffset": "3px",
      "borderRadius": 0
    },
    "&::part(button):hover": {
      "color": "#ffffff !important",
      "background": "transparent !important",
      "textDecorationThickness": "2px"
    },
    "&::part(button):focus-visible": {
      "outline": "2px solid #85bc7a",
      "outlineOffset": "3px"
    }
  },
  "deepDialog": {
    "--ui-color-surface": "#181914",
    "&::part(dialog)": {
      "width": "min(94vw, 1120px) !important",
      "maxHeight": "92dvh",
      "border": "1px solid rgba(236,222,184,.26)",
      "color": "#eadfc8"
    },
    "&::part(header)": {
      "background": "#181914",
      "padding": "0.75rem 1rem"
    },
    "&::part(body)": {
      "padding": "clamp(1rem,2.4vw,2rem)",
      "minHeight": 0
    },
    "&::part(footer)": {
      "display": "none"
    }
  },
  "deepContent": {
    "display": "block",
    "minWidth": 0,
    "&::part(stack)": {
      "minWidth": 0,
      "width": "100%"
    },
    "& [data-dive-heading]": {
      "--_color": "#ffffff",
      "--_size": "1.25rem",
      "--_line": 1.35,
      "display": "block",
      "fontWeight": 600
    },
    "& [data-dive-body]": {
      "--_color": "#eadfc8",
      "--_size": "1rem",
      "--_line": 1.65,
      "display": "block"
    },
    "& [data-dive-caption]": {
      "--_color": "#c5bda8",
      "--_size": ".85rem",
      "--_line": 1.45,
      "display": "block"
    },
    "& [data-dive-figure]": {
      "display": "block",
      "margin": 0,
      "border": "1px solid rgba(236,222,184,.15)",
      "borderRadius": ".65rem",
      "overflow": "hidden",
      "background": "#11120f"
    },
    "& [data-dive-image]": {
      "display": "block",
      "width": "100%",
      "height": "auto",
      "maxHeight": "65dvh",
      "objectFit": "contain"
    },
    "& [data-dive-diagram]": {
      "display": "block",
      "width": "100%",
      "height": "auto"
    },
    "& [data-dive-link]": {
      "display": "block",
      "color": "#ed7166",
      "overflowWrap": "anywhere"
    }
  },
  "slotMediaGrid": {
    "display": "block",
    "minWidth": 0,
    "background": "#0c0d0b",
    "borderBottom": "1px solid rgba(236,222,184,.15)",
    "&::part(grid)": {
      "gridTemplateColumns": "repeat(3,minmax(0,1fr)) !important",
      "gap": "8px !important",
      "alignItems": "center"
    },
    "& img": {
      "width": "100%",
      "height": "auto",
      "objectFit": "contain",
      "aspectRatio": "16/10"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    }
  }
};

export function compilePortfolioStyles() {
  const collector = createServerStyleCollector("portfolio");
  const classes = Object.fromEntries(Object.entries(portfolioStyles).map(([name, style]) => [name, collector.css(style, name)]));
  return { classes, css: collector.getCSS() + "\n" };
}
