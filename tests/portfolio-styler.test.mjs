import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { compilePortfolioStyles } from "../assets/portfolio-styler.js";
import { fitProjection } from "../assets/tesseract-fit.js";
const html = await readFile(new URL("../index.html", import.meta.url), "utf8");
const { classes, css } = compilePortfolioStyles();
assert.equal(css, await readFile(new URL("../assets/portfolio-styler.generated.css", import.meta.url), "utf8"));
const main = html.match(/<main[^>]+id="welcome">[\s\S]*?<\/main>/)[0];
assert(!/<style\b|\sstyle=/.test(main));
assert(!/<nav\b/.test(main));
assert(main.includes("tesseract-canvas"));
assert(!main.includes('id="research"'));
assert(!main.includes('id="publications-button"'));
assert(!main.includes('id="publications-dialog"'));
assert(main.includes('assets/portfolio/ryan-p-walsh.webp'));
assert.equal((main.match(/data-rs-style="cardFooter"/g) || []).length, 11);
assert(main.indexOf('aria-label="Castlehale Press"') < main.indexOf('aria-label="StayPracticed"'));
assert(main.indexOf('aria-label="StayPracticed"') < main.indexOf('id="risklab"'));
assert(main.indexOf('id="risklab"') < main.indexOf('aria-label="SCCE"'));
assert(main.includes("independent Rust operating system for x86-64 and AArch64"));
assert(!main.includes("tesseract-toggle"));
assert(!/<ui-icon-button\b/.test(main));
const books = main.match(/<section id="books"[\s\S]*?<\/section>/)[0];
assert.equal((main.replace(books, "").match(/<img\b/g) || []).length, 18);
for (const slug of ["technical-interview-field-manual-foundations", "technical-interview-field-manual-vol-2", "technical-interview-field-manual-vol-3", "human-factors-and-soft-skills"]) {
  assert(books.includes('href="https://castlehalepress.com/downloads/arcs/' + slug + '-arc.epub"'));
  assert(books.includes('src="https://castlehalepress.com/assets/books/' + slug + '-ryan-'));
}
assert.equal((main.match(/data-case-study="/g) || []).length, 8);
assert(main.includes('id="case-study-dialog"'));
assert.equal((main.match(/role="article"/g) || []).length, 15);
assert(main.includes("staypracticed-learning-catalog.jpg") && main.includes("staypracticed-tests-passing.jpg"));
for (const [, names, assigned] of html.matchAll(/data-rs-style="([^"]+)" class="([^"]*)"/g)) assert.equal(assigned, names.split(/\s+/).map(k => classes[k]).join(" "));
const tangent = Math.tan(25 * Math.PI / 180);
for (const aspect of [0.25,0.5,1,1.5,2,4]) for (let n=0;n<500;n++) {
  const angle=n*0.1, vertices=Array.from({length:16}, (_,i)=>[Math.cos(angle+i)*2,Math.sin(angle+i)*2,Math.cos(i*0.7+angle)]);
  const scale=fitProjection(vertices,aspect,5.2,tangent);
  for (const [x,y,z] of vertices) { const depth=5.2-scale*z; assert(Math.max(Math.abs(scale*x)/(depth*tangent*aspect),Math.abs(scale*y)/(depth*tangent)) <= 0.910001); }
}
console.log("Portfolio RiskLab classes, preserved media and tesseract framing verified.");
