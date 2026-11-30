// Catalog snapshot from the publisher-books data used by StayPracticed.
let loading;
let initialized = false;
let inertElements = [];
const byId = id => document.getElementById(id);
const dialog = () => byId("publications-dialog");
const trigger = () => byId("publications-button");
function el(tag, attributes = {}, text) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(attributes)) node.setAttribute(name, String(value));
  if (text !== undefined) node.textContent = text;
  return node;
}
function renderBook(book) {
  const card = el("ui-card", {"data-publication-card": "", variant: "outlined", role: "article", "aria-label": book.title});
  const title = el("ui-link", {"data-publication-title": "", href: "https://castlehalepress.com/books/" + encodeURIComponent(book.slug), target: "_blank", underline: "hover"}, book.title);
  const cover = el("img", {"data-publication-cover": "", src: book.cover, alt: book.title + " cover", width: book.width, height: book.height, loading: "lazy", decoding: "async"});
  card.append(cover, title);
  if (book.subtitle) card.append(el("ui-typography", {"data-publication-meta": "", variant:"body"}, book.subtitle));
  if (book.status !== "published") card.append(el("ui-typography", {"data-publication-meta": "", variant:"body"}, "Forthcoming"));
  return card;
}
function close() {
  dialog().hidden = true;
  for (const node of inertElements) node.inert = false;
  inertElements = [];
  trigger()?.focus();
}
export async function openPublications() {
  const surface = dialog();
  if (!initialized) {
    surface.addEventListener("ui-close", close);
    initialized = true;
  }
  if (surface.open) return;
  inertElements = [...surface.parentElement.children].filter(node => node !== surface && !node.inert);
  for (const node of inertElements) node.inert = true;
  surface.hidden = false;
  surface.open = true;
  surface.shadowRoot?.querySelector("[part=close]")?.focus();
  if (!loading) {
    const status = byId("publications-status");
    status.textContent = "Loading catalog…";
    loading = fetch(new URL("./portfolio-publications.json?v=2", import.meta.url)).then(response => {
      if (!response.ok) throw Error("Catalog unavailable");
      return response.json();
    }).then(books => {
      if (!Array.isArray(books) || books.length !== 148) throw Error("Incomplete catalog");
      const shelves = [];
      for (const book of books) {
        let shelf=shelves[shelves.length-1];
        if(!shelf||shelf.title!==book.seriesTitle){shelf={title:book.seriesTitle,books:[]};shelves.push(shelf);}
        shelf.books.push(book);
      }
      byId("publications-grid").replaceChildren(...shelves.map(shelf=>{
        const section=el("section",{"data-publication-series":"","aria-label":shelf.title});
        const heading=el("ui-typography",{"data-publication-series-title":"",variant:"h3",weight:600},shelf.title);
        const grid=el("ui-grid",{"data-publication-grid":"",columns:"repeat(4,minmax(0,1fr))",gap:"12px"});
        grid.append(...shelf.books.map(renderBook));section.append(heading,grid);return section;
      }));
      status.textContent = "";
    }).catch(() => {
      loading = undefined;
      status.textContent = "The catalog could not load. Close and reopen to try again.";
    });
  }
  await loading;
}
