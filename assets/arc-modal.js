// Castlehale's public ARC reader. Ordinary links also work in a new tab.
(() => {
  const publisher = 'https://castlehalepress.com';
  const titles = new Map([
    ['technical-interview-field-manual-foundations','Foundations'],
    ['technical-interview-field-manual-vol-2','Applied Rounds'],
    ['technical-interview-field-manual-vol-3','Advanced Rounds'],
    ['human-factors-and-soft-skills','Human Factors and Soft Skills'],
  ]);
  let active;
  function close(){active?.dialog.close();}
  addEventListener('message',event=>{
    if(active && event.origin===active.origin && event.source===active.frame.contentWindow && event.data?.action==='castlehale-close-arc')close();
  });
  document.addEventListener('click',event=>{
    if(active||event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey||!HTMLDialogElement.prototype.showModal)return;
    const link=event.composedPath().find(n=>n instanceof HTMLAnchorElement);
    if(!link)return;
    const url=new URL(link.href), title=titles.get(url.searchParams.get('book'));
    if(!title||url.pathname!=='/arc-reader/'||!(url.origin===publisher||url.origin===location.origin))return;
    event.preventDefault();
    const dialog=document.createElement('dialog');dialog.className='castlehale-arc-dialog';dialog.setAttribute('aria-label',title+' · Book reader');
    const bar=document.createElement('header'), heading=document.createElement('strong'),button=document.createElement('button');
    heading.textContent=title;button.type='button';button.textContent='Close';button.setAttribute('aria-label','Close book reader');button.autofocus=true;button.onclick=close;
    const frame=document.createElement('iframe');frame.title=title+' by Ryan P. Walsh';frame.src=url.href;
    bar.append(heading,button);dialog.append(bar,frame);document.body.append(dialog);active={dialog,frame,origin:url.origin};
    dialog.addEventListener('close',()=>{dialog.remove();active=null;if(link.isConnected)link.focus({preventScroll:true});},{once:true});
    dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close();}});
    dialog.showModal();
  });
})();
