// The href remains a usable PDF link when the reader is unavailable or a new tab is requested.
export function installCaseStudyReader() {
  const trigger = document.querySelector('[data-case-study="castlehale"]');
  const dialog = document.getElementById("case-study-dialog");
  const reader = document.getElementById("case-study-reader");
  const openLink = document.getElementById("case-study-open");
  const downloadLink = document.getElementById("case-study-download");
  if (!trigger || !dialog || !reader || !openLink || !downloadLink) return;

  let inertElements = [];
  let active = false;
  const anchor = node => node.shadowRoot?.querySelector("a");
  const closeButton = () => dialog.shadowRoot?.querySelector('[part="close"]');
  const focus = node => node?.focus({ preventScroll: true });

  anchor(trigger)?.setAttribute("aria-haspopup", "dialog");
  anchor(trigger)?.setAttribute("aria-controls", "case-study-dialog");
  anchor(openLink)?.setAttribute("rel", "noopener");
  anchor(downloadLink)?.setAttribute("download", "Castlehale_Press_Engineering_Case_Study.pdf");

  function close() {
    if (!active) return;
    active = false;
    dialog.hidden = true;
    for (const node of inertElements) node.inert = false;
    inertElements = [];
    document.documentElement.removeAttribute("data-case-study-open");
    focus(anchor(trigger) || trigger);
  }

  dialog.addEventListener("ui-close", close);
  dialog.addEventListener("keydown", event => {
    if (!active || event.key !== "Tab") return;
    const first = closeButton();
    const last = reader;
    const target = event.composedPath()[0];
    if (event.shiftKey && target === first) {
      event.preventDefault();
      focus(last);
    } else if (!event.shiftKey && target === last) {
      event.preventDefault();
      focus(first);
    }
  });
  document.addEventListener("focusin", event => {
    if (active && !event.composedPath().includes(dialog)) focus(closeButton());
  });

  trigger.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (active) return;
    active = true;
    inertElements = [...dialog.parentElement.children].filter(node => node !== dialog && !node.inert);
    for (const node of inertElements) node.inert = true;
    document.documentElement.setAttribute("data-case-study-open", "");
    if (!reader.hasAttribute("src")) reader.src = reader.dataset.src;
    dialog.hidden = false;
    dialog.open = true;
    // RiskLab recreates its shadow content when open changes.
    dialog.shadowRoot?.querySelector('[role="dialog"]')?.setAttribute("aria-label", "Castlehale Press engineering case study");
    closeButton()?.setAttribute("aria-label", "Close Castlehale Press case study");
    focus(closeButton());
  });
}
