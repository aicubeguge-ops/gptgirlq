import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const $=id=>document.querySelector(id)
const renderer=new T.WebGLRenderer({canvas:$('canvas'),antialias:true,alpha:true,powerPreference:'high-performance'})
renderer.setPixelRatio(Math.min(2,devicePixelRatio))
const world=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,.01,32)
const controls=new OrbitControls(cam,renderer.domElement)
controls.enablePan=false;controls.minZoom=.55;controls.maxZoom=4;controls.autoRotateSpeed=1.45
const options=['Neutral','Smile','Joy','Blink','Blink.L','Blink.R','Angry','Sad','Surprise','Shy','Sleepy','Open','A','I','U','E','O']
const cn=['自然','微笑','开心','闭眼','左眨眼','右眨眼','生气','委屈','惊讶','害羞','困倦','张嘴','A','I','U','E','O']
options.forEach((v,j)=>$('#expr').add(new Option(j>11?'口型 '+v:'表情 · '+cn[j],v)))
const actors=[]
let folding=0,goal=0
const hinges=[]
function bindFold(root){
 // Convert the six axes of the Blender test pose into each bone's rest space.
 root.updateMatrixWorld(true)
 const bones=new Map()
 root.traverse(o=>{if(o.isBone)bones.set(o.name.replaceAll('.',''),o)})
 function attach(label,xyz,angle){
  const bone=bones.get(label),rest=bone.quaternion.clone()
  const axis=new T.Vector3(...xyz).normalize().applyQuaternion(bone.getWorldQuaternion(new T.Quaternion()).invert())
  hinges.push({bone,rest,fold:rest.clone().multiply(new T.Quaternion().setFromAxisAngle(axis,angle*Math.PI/180))})
 }
 for(const [end,sign] of [['L',1],['R',-1]]){
  attach('Wing'+end,[0,sign,0],5)
  attach('WingTip'+end,[-.65,-.32*sign,-.65*sign],34)
 }
 attach('Mane',[1,0,0],5)
 attach('ManeEnd',[1,0,0],-12)
 $('#wing').disabled=false
}
function setWing(v){
 goal=v
 $('#wing').setAttribute('aria-pressed',String(!!goal))
 $('#wing').textContent=goal?'展翼':'收翼'
}
$('#wing').onclick=()=>setWing(1-goal)
function express(){
 const name=$('#expr').value
 for(const item of actors){item.morphTargetInfluences.fill(0);const id=item.morphTargetDictionary[name];if(id!==undefined)item.morphTargetInfluences[id]=1}
 draw()
}
$('#expr').onchange=express
let dirty=true
function draw(){dirty=true}
let portrait=new URLSearchParams(location.search).get('face')==='1'
function zoomHead(){
 const w=innerWidth,h=innerHeight
 return (cam.top-cam.bottom)/Math.max(w<=1160?1.32:1.24,1.13*h/w)
}
function toggleLabel(){
 $('#portrait').setAttribute('aria-pressed',String(portrait))
 $('#portrait').textContent=portrait?'查看全身':'面部特写'
}
function resize(){
 let w=innerWidth,h=innerHeight,small=w<=1160
 let scale=Math.max(small?2.88:2.48,1.65*h/w)
 cam.left=-scale*w/(2*h);cam.right=-cam.left;cam.top=scale*(small?.455:.482);cam.bottom=cam.top-scale
 if(portrait)cam.zoom=zoomHead()
 cam.updateProjectionMatrix();renderer.setSize(w,h);draw()
}
function rotate(value){controls.autoRotate=value;$('#auto').setAttribute('aria-pressed',String(value))}
function clear(){document.querySelectorAll('[data-angle]').forEach(e=>e.setAttribute('aria-pressed','false'))}
function view(angle){
 rotate(false);clear()
 const phi=angle*Math.PI/180
 toggleLabel();controls.target.set(0,portrait?1.488:.997,!portrait&&angle===90?-.106:0);cam.position.copy(controls.target).add(new T.Vector3(5*Math.sin(phi),angle===42?.26:0,5*Math.cos(phi)));cam.zoom=portrait?zoomHead():1;cam.updateProjectionMatrix();controls.update()
 document.querySelector('[data-angle="'+angle+'"]').setAttribute('aria-pressed','true');draw()
}
document.querySelectorAll('[data-angle]').forEach(e=>e.onclick=()=>view(+e.dataset.angle))
$('#auto').onclick=()=>{clear();rotate(!controls.autoRotate)}
$('#portrait').onclick=()=>{
 portrait=!portrait
 const direction=cam.position.clone().sub(controls.target)
 controls.target.set(0,portrait?1.488:.997,!portrait&&Math.abs(direction.x-5)<.01?-.106:0)
 cam.position.copy(controls.target).add(direction);cam.zoom=portrait?zoomHead():1
 cam.updateProjectionMatrix();controls.update();toggleLabel();draw()
}
$('#reset').onclick=()=>{setWing(0);portrait=false;$('#expr').value='Neutral';express();view(0)}
$('#dl').onclick=()=>$('dialog').showModal()
if(location.search.includes('files=1'))$('#bundle').hidden=false
controls.addEventListener('start',()=>{rotate(false);clear()})
controls.addEventListener('change',draw)
addEventListener('resize',resize);resize();view(0)
world.add(new T.HemisphereLight(0xfffaff,0xb4a2d3,1.86))
function light(x,y,z,c,i){const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);world.add(l)}
light(-3,5,4,0xfff7ed,1.26);light(4,2,-3,0xe1d4ff,1.63);light(1,1,3,0xf8ebff,.43)
const tex=document.createElement('canvas');tex.width=tex.height=256
const ctx=tex.getContext('2d'),grad=ctx.createRadialGradient(128,128,2,128,128,124)
grad.addColorStop(0,'#58407166');grad.addColorStop(1,'#52346500');ctx.fillStyle=grad;ctx.fillRect(0,0,256,256)
const shadow=new T.Mesh(new T.PlaneGeometry(1.53,.27),new T.MeshBasicMaterial({transparent:true,map:new T.CanvasTexture(tex),depthWrite:false}))
shadow.position.set(0,.006,-.11);world.add(shadow)
new GLTFLoader().load('../Models/GPT-Dragon-Girl.glb',g=>{
 g.scene.traverse(o=>{
 if(!o.isMesh)return
 if(o.morphTargetDictionary)actors.push(o)
 const m=o.material
 if(m.name.includes('Iris'))o.material=new T.MeshBasicMaterial({map:m.map,side:T.DoubleSide})
 else {m.transmission=0;if(m.name.includes('Peach')){m.emissiveMap=m.map;m.emissive.setRGB(.731,.713,.713);m.color.setScalar(.275)}if(m.name.includes('Moonlight')){m.emissiveMap=m.map;m.emissive.setRGB(.31,.29,.36);m.color.setScalar(.72)}m.metalness*=.66;m.roughness=Math.max(.45,m.roughness);m.side=T.DoubleSide
  if(m.name.includes('Wing')){
   // Treat the two faces of the closed web as tinted thin sheets.
   m.transparent=true;m.depthWrite=false;m.opacity=.64;m.roughness=.48;m.side=T.DoubleSide
   o.renderOrder=2
  }else if(/Satin|Moonlight|Pearl|Silver|Amethyst/.test(m.name)){
   m.onBeforeCompile=shader=>{
    shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>', `
      float glaze = pow(1.0 - abs(dot(normal,normalize(vViewPosition))),3.2);
      outgoingLight=mix(outgoingLight,vec3(.18,.095,.27),.49*glaze);
      #include <opaque_fragment>
    `)
   }
  }
 }
 })
 world.add(g.scene);bindFold(g.scene);express();$('#status').remove()
 document.body.dataset.loaded=String(actors.length)
},undefined,err=>{console.error(err);$('#status').textContent='加载失败，请从项目根目录启动 HTTP 服务。'})
const clock=new T.Clock()
function step(){
 requestAnimationFrame(step)
 const dt=clock.getDelta()
 if(folding!==goal){
  const t=matchMedia('(prefers-reduced-motion:reduce)').matches?1:Math.min(1,Math.max(.012,dt)*1.48)
  folding=goal?Math.min(1,folding+t):Math.max(0,folding-t)
  const phase=folding*folding*(3-2*folding)
  for(const h of hinges)h.bone.quaternion.slerpQuaternions(h.rest,h.fold,phase)
  document.body.dataset.fold=String(folding)
  draw()
 }
 if(controls.autoRotate)controls.update(Math.min(dt,.1))
 if(dirty){shadow.quaternion.copy(cam.quaternion);renderer.render(world,cam);dirty=false}
}
step()
