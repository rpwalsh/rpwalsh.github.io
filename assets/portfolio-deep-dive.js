import dives from "./portfolio-deep-dives.js?v=1";
const byId = id => document.getElementById(id);
const el = (tag, attrs={}, text) => {const node=document.createElement(tag);for(const [key,val] of Object.entries(attrs))node.setAttribute(key,String(val));if(text!==undefined)node.textContent=text;return node;};
const svgNS="http://www.w3.org/2000/svg";
function svgEl(tag,attrs,text){const node=document.createElementNS(svgNS,tag);for(const [key,val] of Object.entries(attrs))node.setAttribute(key,String(val));if(text!==undefined)node.textContent=text;return node;}
function diagram(d){
 const s=svgEl("svg",{"data-dive-diagram":"","viewBox":"0 0 720 408",role:"img","aria-label":d.flow.join(" to ")});
 s.append(svgEl("rect",{x:0,y:0,width:720,height:408,rx:12,fill:"#17151b"}));
 const colors=["#ef91bd","#67c8bd","#d9b66f","#67c8bd"];
 d.flow.forEach((name,i)=>{
  const y=20+i*96;
  s.append(svgEl("rect",{x:35,y,width:650,height:68,rx:9,fill:"#222127",stroke:colors[i],"stroke-opacity":.8}));
  s.append(svgEl("rect",{x:35,y:y+10,width:4,height:48,rx:2,fill:colors[i]}));
  s.append(svgEl("text",{x:55,y:y+42,fill:colors[i],"font-size":16,"font-family":"Inter, sans-serif","font-weight":600},String(i+1).padStart(2,"0")));
  const words=name.split(" ");let lines=[""];for(const w of words){let n=lines.length-1;if((lines[n]+" "+w).length>48&&lines[n])lines.push(w);else lines[n]+=(lines[n]?" ":"")+w;}
  lines.forEach((line,j)=>s.append(svgEl("text",{x:104,y:y+40-(lines.length-1)*10+j*20,fill:"#f5efe6","font-family":"Inter, sans-serif","font-size":19},line)));
  if(i<3)s.append(svgEl("path",{d:"M360 "+(y+68)+" V"+(y+92)+" m-6 -6 l6 6 6 -6",fill:"none",stroke:"#67c8bd","stroke-width":1.8,"stroke-linecap":"round","stroke-linejoin":"round"}));
 });return s;
}
function typ(text,heading=false){return el("ui-typography",{[heading?"data-dive-heading":"data-dive-body"]:"",variant:heading?"h3":"body",weight:heading?600:400},text);}
function section(title,body){const stack=el("ui-stack",{gap:".45rem"});stack.append(typ(title,true),typ(body));return stack;}
function render(d){
 const target=byId("deep-dive-content");byId("deep-dive-title").textContent=d.title+" · Engineering Deep Dive";
 const figure=el("figure",{"data-dive-figure":""});figure.append(diagram(d));
 const nodes=[section(d.heading,d.intro),figure,el("ui-typography",{"data-dive-caption":"",variant:"caption"},"Architecture overview · conceptual system boundaries, not a runtime trace"),section("Implementation",d.architecture),section("Architectural decisions",d.decision),section("Engineering evidence",d.verification)];
 if(d.images.length){const images=el("ui-stack",{gap:".65rem"});images.append(typ("Product captures",true));for(const file of d.images){const f=el("figure",{"data-dive-figure":""});f.append(el("img",{"data-dive-image":"",src:file.startsWith("https://")?file:"./assets/portfolio/"+file,alt:d.title+" product screenshot",loading:"lazy",decoding:"async"}));images.append(f);}nodes.push(images);}
 if(d.repo){const refs=el("ui-stack",{gap:".45rem"});refs.append(typ("Inspect the implementation",true));refs.append(el("ui-link",{"data-dive-link":"",href:"https://github.com/devgrrl/"+d.repo,target:"_blank",underline:"hover"},d.privateRepo?"Repository (private; access required)":"Repository"));for(const path of d.refs)refs.append(el("ui-link",{"data-dive-link":"",href:"https://github.com/devgrrl/"+d.repo+"/blob/main/"+path.split("/").map(encodeURIComponent).join("/"),target:"_blank",underline:"hover"},path));if(d.id==="risklab")for(const name of ["risklab-charts","risklab-styler","risklab-icons","risklab-mission"])refs.append(el("ui-link",{"data-dive-link":"",href:"https://github.com/devgrrl/"+name,target:"_blank",underline:"hover"},name));nodes.push(refs);}
 if(d.id==="stay")nodes.push(el("ui-link",{"data-dive-link":"",href:"https://staypracticed.com/",target:"_blank",underline:"hover"},"Visit StayPracticed"));
 target.replaceChildren(...nodes);
}
export function installDeepDives(){
 const surface=byId("deep-dive-dialog");let trigger;let inert=[];
 surface.addEventListener("ui-close",()=>{surface.hidden=true;for(const node of inert)node.inert=false;inert=[];trigger?.focus();trigger=undefined;});
 for(const b of document.querySelectorAll("[data-deep-dive]"))b.addEventListener("click",()=>{const d=dives[b.dataset.deepDive];if(!d||surface.open)return;trigger=b;render(d);inert=[...surface.parentElement.children].filter(node=>node!==surface&&!node.inert);for(const node of inert)node.inert=true;surface.hidden=false;surface.open=true;surface.shadowRoot?.querySelector("[part=close]")?.focus();});
}
