// Progressive enhancement: every paper link is also a normal same-origin PDF URL.
const links = document.querySelectorAll("a[data-paper-title]");
if (links.length && typeof HTMLDialogElement !== "undefined" && typeof HTMLDialogElement.prototype.showModal === "function") {
  const dialog = document.createElement("dialog");
  dialog.className = "paper-dialog";
  dialog.setAttribute("aria-labelledby","paper-dialog-title");
  dialog.innerHTML = '<header class="paper-dialog-head"><h2 id="paper-dialog-title" class="paper-dialog-title"></h2><button class="paper-dialog-close" type="button" aria-label="Close paper">×</button></header><div class="paper-dialog-body"><iframe class="paper-native-frame" title="PDF document" hidden></iframe><div class="paper-mobile-reader" hidden><p class="paper-loading" role="status">Loading document…</p><canvas hidden aria-label="PDF page"></canvas><div class="paper-visually-hidden" aria-live="off" data-page-text></div></div></div><footer class="paper-dialog-foot"><div class="paper-page-nav" hidden><button class="paper-nav-button" type="button" data-prev aria-label="Previous page">‹</button><span class="paper-page-indicator" role="status"></span><button class="paper-nav-button" type="button" data-next aria-label="Next page">›</button></div><div class="paper-dialog-actions"><a data-open target="_blank" rel="noopener">Open PDF in new tab</a><a class="paper-download" data-download download>Download PDF</a></div></footer>';
  document.body.append(dialog);
  const title = dialog.querySelector("h2"), close = dialog.querySelector(".paper-dialog-close");
  const body = dialog.querySelector(".paper-dialog-body"), frame = dialog.querySelector("iframe");
  const mobile = dialog.querySelector(".paper-mobile-reader"), canvas = mobile.querySelector("canvas");
  const status = mobile.querySelector(".paper-loading"), pageText = mobile.querySelector("[data-page-text]");
  const nav = dialog.querySelector(".paper-page-nav"), indicator = nav.querySelector(".paper-page-indicator");
  const prev = nav.querySelector("[data-prev]"), next = nav.querySelector("[data-next]");
  const download = dialog.querySelector("[data-download]"), direct = dialog.querySelector("[data-open]");
  let opener, serial=0, pdf=null, loading=null, activeRender=null, pageNum=1, renderSerial=0, resizeTimer=0, pdfModule;
  const CDN = "https://cdn.jsdelivr.net/npm/pdfjs-dist@6.5.438/";
  function validPDF(url) {
    return url.origin === location.origin && /^\/papers\/[a-z-]+\.pdf$/.test(url.pathname);
  }
  function clearDocument() {
    ++renderSerial;
    activeRender?.cancel(); activeRender=null;
    const task=loading, doc=pdf; loading=null; pdf=null;
    if (task) Promise.resolve(task.destroy()).catch(()=>{});
    else if(doc) Promise.resolve(doc.destroy()).catch(()=>{});
    clearTimeout(resizeTimer);
    frame.removeAttribute("src"); frame.hidden=true;
    mobile.hidden=true; nav.hidden=true; canvas.hidden=true; pageText.textContent="";
  }
  function nativeReader(url) {
    mobile.hidden=true; nav.hidden=true; frame.hidden=false;
    frame.src=url.href+"#view=FitH&toolbar=1";
  }
  async function renderPage() {
    if(!pdf || !dialog.open)return;
    const doc=pdf, ticket=serial, generation=++renderSerial;
    activeRender?.cancel(); activeRender=null;
    try {
      const page=await doc.getPage(pageNum);
      if(ticket!==serial || generation!==renderSerial || !dialog.open)return;
      const base=page.getViewport({scale:1});
      const width=Math.max(200,mobile.clientWidth-24), scale=width/base.width;
      const pixelRatio=Math.min(2,window.devicePixelRatio||1);
      const viewport=page.getViewport({scale:scale*pixelRatio});
      // Render offscreen: a cancelled render never paints over a newer page.
      const buffer=document.createElement("canvas");buffer.width=Math.ceil(viewport.width);buffer.height=Math.ceil(viewport.height);
      const task=page.render({canvas:buffer,canvasContext:buffer.getContext("2d"),viewport});
      activeRender=task;
      await task.promise;
      if(ticket!==serial || generation!==renderSerial || !dialog.open)return;
      canvas.width=buffer.width;canvas.height=buffer.height;canvas.style.width=width+"px";
      canvas.getContext("2d").drawImage(buffer,0,0);canvas.hidden=false;status.hidden=true;
      indicator.textContent="Page "+pageNum+" / "+doc.numPages;
      prev.disabled=pageNum<=1; next.disabled=pageNum>=doc.numPages;
      const text=await page.getTextContent();
      if(ticket===serial && generation===renderSerial)pageText.textContent=text.items.map(i=>i.str||"").join(" ");
    } catch(error) {
      if(ticket!==serial || generation!==renderSerial || error?.name==="RenderingCancelledException")return;
      status.hidden=false;status.textContent="Inline preview is unavailable. Open or download the original PDF below.";
    }
  }
  async function mobileReader(url,ticket) {
    mobile.hidden=false;status.hidden=false;status.textContent="Loading document…";
    try {
      pdfModule ||= import(CDN+"legacy/build/pdf.min.mjs");
      const lib=await pdfModule;
      if(ticket!==serial || !dialog.open)return;
      lib.GlobalWorkerOptions.workerSrc=CDN+"legacy/build/pdf.worker.min.mjs";
      const task=lib.getDocument({url:url.href,standardFontDataUrl:CDN+"standard_fonts/",isEvalSupported:false,enableXfa:false});
      loading=task;const doc=await task.promise;
      if(ticket!==serial || !dialog.open){Promise.resolve(doc.destroy()).catch(()=>{});return;}
      pdf=doc;pageNum=1;nav.hidden=false;indicator.textContent="Page 1 / "+doc.numPages;
      prev.disabled=true;next.disabled=doc.numPages<=1;await renderPage();
    } catch(error) {
      if(ticket!==serial || !dialog.open)return;
      status.hidden=false;status.textContent="The inline PDF reader is unavailable in this browser. Open or download the original document below.";
    }
  }
  function showPaper(a) {
    const url=new URL(a.href,location.href);
    if(!validPDF(url))return false;
    clearDocument();const ticket=++serial;opener=a;
    title.textContent=a.dataset.paperTitle;frame.title=a.dataset.paperTitle;
    download.href=url.href;download.download=url.pathname.split("/").pop();direct.href=url.href;
    document.body.classList.add("paper-reader-open");
    if(!dialog.open)dialog.showModal();
    close.focus();body.scrollTop=0;
    const small=matchMedia("(max-width: 760px)").matches || navigator.pdfViewerEnabled===false;
    if(small)mobileReader(url,ticket);else nativeReader(url);
    return true;
  }
  document.addEventListener("click",event=>{
    if(event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
    const a=event.target.closest?.("a[data-paper-title]");
    if(a&&showPaper(a))event.preventDefault();
  });
  close.addEventListener("click",()=>dialog.close());
  dialog.addEventListener("close",()=>{
    ++serial;clearDocument();document.body.classList.remove("paper-reader-open");opener?.focus();opener=null;
  });
  dialog.addEventListener("click",e=>{if(e.target===dialog){const b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close();}});
  prev.addEventListener("click",()=>{if(pdf&&pageNum>1){pageNum--;body.scrollTop=0;renderPage();}});
  next.addEventListener("click",()=>{if(pdf&&pageNum<pdf.numPages){pageNum++;body.scrollTop=0;renderPage();}});
  window.addEventListener("resize",()=>{clearTimeout(resizeTimer);if(pdf&&dialog.open)resizeTimer=setTimeout(renderPage,120);});
}
