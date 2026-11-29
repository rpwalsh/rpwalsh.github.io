// Portfolio styles. Output is compiled by the vendored RiskLab Styler.
import { createServerStyleCollector } from "../vendor/styler/server.js";

export const portfolioStyles = {
  "root": {
    "&[data-portfolio-route=portfolio]": {
      "background": "#120f13",
      "color": "#f4edf2"
    },
    "&[data-portfolio-route=portfolio] body": {
      "margin": 0,
      "minHeight": "100vh",
      "background": "radial-gradient(ellipse at 8% 0%, rgba(150,62,105,.12), transparent 35rem), radial-gradient(ellipse at 94% 12%, rgba(48,126,120,.10), transparent 38rem), #120f13",
      "color": "#f4edf2",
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
    }
  },
  "page": {
    "display": "block",
    "boxSizing": "border-box",
    "width": "calc(100% - 2rem)",
    "marginInline": "auto",
    "paddingBlock": "clamp(2rem,3.6vw,3.75rem) 1.5rem",
    "fontFamily": "'Inter', 'Segoe UI', sans-serif",
    "color": "#f4edf2",
    "minWidth": 0,
    "--ui-font-family": "'Inter', 'Segoe UI', sans-serif",
    "--ui-color-surface": "#1c181e",
    "--ui-color-surface-variant": "#211d23",
    "--ui-color-text": "#f4edf2",
    "--ui-color-text-secondary": "#c7bac4",
    "--ui-color-text-inverse": "#120f13",
    "--ui-color-primary": "#ef91bd",
    "--ui-color-primary-hover": "#f4b2d1",
    "--ui-color-primary-subtle": "rgba(239,145,189,.10)",
    "--ui-color-secondary": "#67c8bd",
    "--ui-color-neutral": "#c7bac4",
    "--ui-color-border": "rgba(244, 237, 242, 0.15)",
    "--ui-color-border-strong": "rgba(244,237,242,.26)",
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
      "outline": "2px solid #67c8bd",
      "outlineOffset": 3
    },
    "& [hidden]": {
      "display": "none !important"
    }
  },
  "greeting": {
    "display": "block",
    "margin": "0 0 0.85rem",
    "fontFamily": "Parisienne, 'Segoe Script', cursive",
    "--_size": "clamp(3.5rem,6.2vw,7.25rem)",
    "--_line": 1.12,
    "--_color": "#ef91bd",
    "--_weight": 400,
    "fontWeight": 400,
    "lineHeight": 1.12,
    "letterSpacing": "normal"
  },
  "section": {
    "display": "block",
    "minWidth": 0,
    "paddingBlock": "1.35rem",
    "borderBottom": "1px solid rgba(244, 237, 242, 0.15)",
    "containerType": "inline-size"
  },
  "hero": {
    "display": "block",
    "minWidth": 0,
    "marginBlockEnd": "0.25rem",
    "containerType": "inline-size",
    "&::part(card)": {
      "background": "linear-gradient(125deg, #362332, #211c25 56%, #19302e)",
      "border": "1px solid rgba(244, 237, 242, 0.15)",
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
      }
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
    "display": "block",
    "--_size": "clamp(1.45rem,2vw,1.9rem)",
    "--_line": 1.28,
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "h2": {
    "display": "block",
    "--_size": "1.5rem",
    "--_line": 1.3,
    "letterSpacing": "normal"
  },
  "h3": {
    "display": "block",
    "--_size": "1.13rem",
    "--_line": 1.35,
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "body": {
    "display": "block",
    "--_size": "0.95rem",
    "--_line": 1.65,
    "--_color": "#f4edf2",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "muted": {
    "display": "block",
    "--_size": "0.9rem",
    "--_line": 1.6,
    "--_color": "#c7bac4",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "caption": {
    "display": "block",
    "--_size": "0.77rem",
    "--_line": 1.45,
    "--_color": "#c7bac4",
    "letterSpacing": "normal",
    "overflowWrap": "anywhere"
  },
  "category": {
    "display": "block",
    "--_size": "0.75rem",
    "--_line": 1.4,
    "--_color": "#67c8bd",
    "letterSpacing": "normal"
  },
  "tags": {
    "display": "block",
    "--_size": "0.76rem",
    "--_line": 1.5,
    "--_color": "#c7bac4",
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
    "fontSize": "0.875rem",
    "fontWeight": 550,
    "lineHeight": 1.55,
    "color": "#ef91bd",
    "&:focus-within": {
      "outline": "2px solid #67c8bd",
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
    "height": "clamp(260px,22vw,350px)",
    "&::part(box)": {
      "width": "100%",
      "height": "100%",
      "position": "relative"
    },
    "@container (max-width: 650px)": {
      "height": "clamp(230px,55vw,300px)"
    }
  },
  "canvas": {
    "display": "block",
    "width": "100%",
    "height": "100%"
  },
  "pause": {
    "display": "inline-flex",
    "position": "absolute",
    "right": 0,
    "bottom": 0,
    "color": "#c7bac4",
    "--ui-color-text": "#c7bac4",
    "& svg": {
      "width": "1rem",
      "height": "1rem",
      "fill": "none",
      "stroke": "currentColor",
      "strokeWidth": 1.8,
      "strokeLinecap": "round"
    }
  },
  "projects": {
    "display": "block",
    "minWidth": 0,
    "marginBlockStart": "1rem",
    "&::part(grid)": {
      "alignItems": "start",
      "gridTemplateColumns": "repeat(2,minmax(0,1fr)) !important"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    }
  },
  "card": {
    "display": "block",
    "minWidth": 0,
    "&::part(card)": {
      "border": "1px solid rgba(244, 237, 242, 0.15)",
      "borderRadius": "0.65rem",
      "boxShadow": "none",
      "background": "#1b171d"
    },
    "&::part(header)": {
      "display": "none"
    },
    "&::part(footer)": {
      "display": "none"
    },
    "&::part(body)": {
      "padding": 0,
      "minWidth": 0
    }
  },
  "lead": {
    "gridColumn": "1 / -1"
  },
  "media": {
    "display": "block",
    "minWidth": 0,
    "background": "#100e12",
    "borderBottom": "1px solid rgba(244, 237, 242, 0.15)"
  },
  "mediaGrid": {
    "display": "block",
    "minWidth": 0,
    "background": "#100e12",
    "borderBottom": "1px solid rgba(244, 237, 242, 0.15)",
    "&::part(grid)": {
      "gridTemplateColumns": "repeat(2,minmax(0,1fr)) !important",
      "gap": "1px !important"
    },
    "@container (max-width: 640px)": {
      "&::part(grid)": {
        "gridTemplateColumns": "minmax(0,1fr) !important"
      }
    }
  },
  "screenshot": {
    "display": "block",
    "width": "100%",
    "height": "auto",
    "aspectRatio": "16/9",
    "objectFit": "contain",
    "maxHeight": "300px"
  },
  "copy": {
    "display": "block",
    "minWidth": 0,
    "padding": "0.9rem 1rem",
    "&::part(stack)": {
      "width": "100%",
      "minWidth": 0
    }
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
      "border": "1px solid rgba(244, 237, 242, 0.15)",
      "borderRadius": "0.55rem",
      "boxShadow": "none",
      "background": "#1b171d"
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
    "paddingBlock": "1rem 0.25rem",
    "&::part(stack)": {
      "width": "100%",
      "flexWrap": "wrap",
      "justifyContent": "space-between"
    }
  },
  "divider": {
    "marginBlockStart": "1rem",
    "paddingBlockStart": "0.65rem",
    "borderTop": "1px solid rgba(244, 237, 242, 0.15)"
  }
};

export function compilePortfolioStyles() {
  const collector = createServerStyleCollector("portfolio");
  const classes = Object.fromEntries(Object.entries(portfolioStyles).map(([name, style]) => [name, collector.css(style, name)]));
  return { classes, css: collector.getCSS() + "\n" };
}
