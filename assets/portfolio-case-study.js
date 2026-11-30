// The href remains a usable PDF link when the reader is unavailable or a new tab is requested.
export function installCaseStudyReader() {
  const cases = {
    castlehale: { title: "Castlehale Press", filename: "Castlehale_Press_Engineering_Case_Study.pdf" },
    stay: { title: "StayPracticed", filename: "StayPracticed_Engineering_Case_Study.pdf" },
    risklab: { title: "RiskLab", filename: "RiskLab_Engineering_Case_Study.pdf" },
    mission: { title: "RiskLab Mission", filename: "RiskLab_Mission_Engineering_Case_Study.pdf" },
    scce: { title: "SCCE", filename: "SCCE_Engineering_Case_Study.pdf" },
    laplacianos: { title: "LaplacianOS", filename: "LaplacianOS_Engineering_Case_Study.pdf" },
    dispatch: { title: "DispatchLayer", filename: "DispatchLayer_Engineering_Case_Study.pdf" },
    guardrails: { title: "Agentic Guardrails", filename: "Agentic_Guardrails_Engineering_Case_Study.pdf" },
  };
  const triggers = [...document.querySelectorAll("[data-case-study]")].filter(trigger => cases[trigger.dataset.caseStudy]);
  const dialog = document.getElementById("case-study-dialog");
  const title = dialog?.querySelector('[slot="header"]');
  const reader = document.getElementById("case-study-reader");
  const openLink = document.getElementById("case-study-open");
  const downloadLink = document.getElementById("case-study-download");
  if (!triggers.length || !dialog || !title || !reader || !openLink || !downloadLink) return;

  let inertElements = [];
  let activeTrigger = null;
  const anchor = node => node?.shadowRoot?.querySelector("a");
  const closeButton = () => dialog.shadowRoot?.querySelector('[part="close"]');
  const focus = node => node?.focus({ preventScroll: true });

  for (const trigger of triggers) {
    anchor(trigger)?.setAttribute("aria-haspopup", "dialog");
    anchor(trigger)?.setAttribute("aria-controls", "case-study-dialog");
  }

  function close() {
    if (!activeTrigger) return;
    const trigger = activeTrigger;
    activeTrigger = null;
    dialog.hidden = true;
    for (const node of inertElements) node.inert = false;
    inertElements = [];
    document.documentElement.removeAttribute("data-case-study-open");
    focus(anchor(trigger) || trigger);
  }

  dialog.addEventListener("ui-close", close);
  dialog.addEventListener("keydown", event => {
    if (!activeTrigger || event.key !== "Tab") return;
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
    if (activeTrigger && !event.composedPath().includes(dialog)) focus(closeButton());
  });

  for (const trigger of triggers) trigger.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const href = trigger.getAttribute("href");
    if (!href) return;
    event.preventDefault();
    if (activeTrigger) return;
    const selected = cases[trigger.dataset.caseStudy];
    activeTrigger = trigger;
    title.textContent = `${selected.title} · Engineering case study`;
    openLink.setAttribute("href", href);
    downloadLink.setAttribute("href", href);
    downloadLink.setAttribute("download", selected.filename);
    // RiskLab links recreate their native anchors when href changes.
    anchor(openLink)?.setAttribute("rel", "noopener");
    anchor(downloadLink)?.setAttribute("download", selected.filename);
    reader.title = `${selected.title} engineering case study PDF`;
    reader.dataset.src = `${href.split("#")[0]}#toolbar=1&navpanes=0&view=FitH`;
    if (reader.getAttribute("src") !== reader.dataset.src) reader.src = reader.dataset.src;
    inertElements = [...dialog.parentElement.children].filter(node => node !== dialog && !node.inert);
    for (const node of inertElements) node.inert = true;
    document.documentElement.setAttribute("data-case-study-open", "");
    dialog.hidden = false;
    dialog.open = true;
    // RiskLab recreates its shadow content when open changes.
    dialog.shadowRoot?.querySelector('[role="dialog"]')?.setAttribute("aria-label", `${selected.title} engineering case study`);
    closeButton()?.setAttribute("aria-label", `Close ${selected.title} case study`);
    focus(closeButton());
  });
}
