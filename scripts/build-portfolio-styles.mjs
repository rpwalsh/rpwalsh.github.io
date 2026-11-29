import { readFile, writeFile } from "node:fs/promises";
import { compilePortfolioStyles } from "../assets/portfolio-styler.js";
const { classes, css } = compilePortfolioStyles();
const htmlUrl = new URL("../index.html", import.meta.url);
const cssUrl = new URL("../assets/portfolio-styler.generated.css", import.meta.url);
const html = await readFile(htmlUrl, "utf8");
const output = html.replace(/data-rs-style="([^"]+)" class="[^"]*"/g, (_, names) => {
  const keys = names.split(/\s+/);
  if (keys.some(key => !classes[key])) throw new Error("Unknown style " + names);
  return 'data-rs-style="' + names + '" class="' + keys.map(key => classes[key]).join(" ") + '"';
});
if (process.argv.includes("--check")) {
  if (output !== html || await readFile(cssUrl, "utf8") !== css) throw new Error("Portfolio styles out of date; run node scripts/build-portfolio-styles.mjs");
} else { await writeFile(htmlUrl, output); await writeFile(cssUrl, css); }
