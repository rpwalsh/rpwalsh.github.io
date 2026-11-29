import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js";
import { fitProjection } from "./tesseract-fit.js";
const container = document.getElementById("portfolio-animation"), canvas = document.getElementById("tesseract-canvas"), toggle = document.getElementById("tesseract-toggle");
if (container && canvas && window.WebGLRenderingContext) {
  const vertices = Array.from({length:16}, (_,i) => [1,2,4,8].map(bit => i & bit ? 1 : -1));
  const edges = [];
  for(let i=0;i<16;i++) for(let j=i+1;j<16;j++){const d=i^j;if(d && (d&(d-1))===0) edges.push([i,j]);}
  function project(vertex,t){let [x,y,z,w]=vertex;const a=t*.6,b=t*.42,c=t*.31;
    [x,y]=[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)];
    [z,w]=[z*Math.cos(b)-w*Math.sin(b),z*Math.sin(b)+w*Math.cos(b)];
    [x,w]=[x*Math.cos(c)-w*Math.sin(c),x*Math.sin(c)+w*Math.cos(c)];
    const p=3.2/(3.2-w);return [x*p,y*p,z*p];}
  const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(50,1,.1,100);camera.position.set(0,0,5.2);
  const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));
  const group=new THREE.Group();scene.add(group);
  const positions=new Float32Array(edges.length*6),colors=new Float32Array(edges.length*6),pink=new THREE.Color("#ef91bd"),teal=new THREE.Color("#67c8bd");
  edges.forEach(([a,b],i)=>{const x=vertices[a][3]>0?pink:teal,y=vertices[b][3]>0?pink:teal;colors.set([x.r,x.g,x.b,y.r,y.g,y.b],i*6);});
  const geometry=new THREE.BufferGeometry();geometry.setAttribute("position",new THREE.BufferAttribute(positions,3));geometry.setAttribute("color",new THREE.BufferAttribute(colors,3));
  const lines=new THREE.LineSegments(geometry,new THREE.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.85}));lines.frustumCulled=false;group.add(lines);
  const pointsGeometry=new THREE.BufferGeometry();pointsGeometry.setAttribute("position",new THREE.BufferAttribute(new Float32Array(48),3));
  const points=new THREE.Points(pointsGeometry,new THREE.PointsMaterial({color:"#fff7fb",size:.05,transparent:true,opacity:.9}));points.frustumCulled=false;group.add(points);
  const motion=matchMedia("(prefers-reduced-motion: reduce)");let paused=motion.matches,time=0,scale=0,previous=0,frame=0;const rotated=new THREE.Vector3();
  function render(){const projected=vertices.map(v=>project(v,time));group.rotation.set(time*(.0007/.006),time*(.0015/.006),0);
    const rotatedVertices=projected.map(v=>rotated.set(...v).applyQuaternion(group.quaternion).toArray());
    const limit=fitProjection(rotatedVertices,camera.aspect,camera.position.z,Math.tan(THREE.MathUtils.degToRad(camera.fov/2)),.91);
    scale=scale===0||limit<scale?limit:scale+(limit-scale)*.1;group.scale.setScalar(scale);
    const p=geometry.attributes.position.array;edges.forEach(([a,b],i)=>{p.set(projected[a],i*6);p.set(projected[b],i*6+3);});geometry.attributes.position.needsUpdate=true;
    projected.forEach((v,i)=>pointsGeometry.attributes.position.array.set(v,i*3));pointsGeometry.attributes.position.needsUpdate=true;renderer.render(scene,camera);}
  function resize(){const width=container.clientWidth,height=container.clientHeight;if(!width||!height)return;renderer.setSize(width,height,false);camera.aspect=width/height;camera.updateProjectionMatrix();scale=0;render();}
  function loop(now){frame=0;if(paused||document.hidden){previous=0;return;}if(previous)time+=Math.min(now-previous,50)*.00036;previous=now;render();frame=requestAnimationFrame(loop);}
  function updateControl(){if(!toggle)return;toggle.hidden=false;toggle.setAttribute("label",paused?"Play tesseract animation":"Pause tesseract animation");toggle.querySelector("use").setAttribute("href","./icons/risklab-icons.svg#risklab-"+(paused?"play":"pause"));}
  function schedule(){if(frame)cancelAnimationFrame(frame);frame=0;previous=0;if(!paused&&!document.hidden)frame=requestAnimationFrame(loop);}
  toggle?.addEventListener("click",()=>{paused=!paused;updateControl();schedule();});motion.addEventListener("change",event=>{paused=event.matches;updateControl();schedule();});document.addEventListener("visibilitychange",schedule);new ResizeObserver(resize).observe(container);resize();updateControl();schedule();
}
