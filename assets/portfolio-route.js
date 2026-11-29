// Explicit RiskLab views and legacy chart bookmarks opt into the demo.
// Tracking, referral and other unrelated parameters must not hide the portfolio.
export function isRiskLabRoute(params){const view=params.get("view");if(["all","mission","dashboard","signals","simple","advanced-view"].includes(view))return true;const chart=params.get("chart");return chart!==null&&/^\d+$/.test(chart)&&Number.isSafeInteger(Number(chart));}
