from pathlib import Path
p=Path('/mnt/data/workfix/index.html')
s=p.read_text()
# UI: preview overlay layer
s=s.replace('<div id="videoTitle" class="video-title"></div>','<div id="videoTitle" class="video-title"></div>\n<div id="videoOverlayPreview" aria-label="Timeline overlays preview" style="position:absolute;inset:0;pointer-events:none;overflow:hidden"></div>')
# video editing controls + overlay tracks
needle='<h3>Selected Clip Trim</h3>'
insert='''<div class="panel" style="margin-top:12px">
<h3>✍️ YouTube Text, Photo & Overlay Tracks</h3>
<p><small>Video ke upar alag layer mein text, photo/logo, subscribe banner aur stickers add karein. Start aur duration seconds mein set karein; ye final export mein bhi dikhenge.</small></p>
<label>Text / Title</label><input id="overlayTextInput" placeholder="Example: Welcome to my channel!">
<div class="toolbar"><label>Text colour <input id="overlayTextColor" type="color" value="#ffffff"></label><label>Font size <input id="overlayFontSize" type="number" min="14" max="120" value="48" style="width:80px"></label><label>Start (sec) <input id="overlayTextStart" type="number" min="0" step="0.1" value="0" style="width:85px"></label><label>Duration (sec) <input id="overlayTextDuration" type="number" min="0.2" max="600" step="0.1" value="4" style="width:85px"></label></div>
<div class="toolbar"><button onclick="addTextOverlay()">＋ Add Text to Video</button><button onclick="addTitlePreset('YouTube Intro')">▶ YouTube Intro</button><button onclick="addTitlePreset('Subscribe')">🔔 Subscribe Banner</button><button onclick="addTitlePreset('Lower Third')">▰ Lower Third</button></div>
<label>＋ Add Photo / Logo / PNG Overlay</label><input id="overlayImageUpload" type="file" accept="image/*">
<div class="toolbar"><label>Photo start (sec) <input id="overlayImageStart" type="number" min="0" step="0.1" value="0" style="width:85px"></label><label>Duration (sec) <input id="overlayImageDuration" type="number" min="0.2" max="600" step="0.1" value="4" style="width:85px"></label><label>Size (%) <input id="overlayImageScale" type="number" min="5" max="100" value="25" style="width:75px"></label><button onclick="addImageOverlayFromInput()">＋ Add Photo Overlay</button></div>
<div class="toolbar"><button onclick="addVideoTemplatePreset('YouTube Intro')">🎬 YouTube Intro Template</button><button onclick="addVideoTemplatePreset('Vlog')">📹 Vlog Template</button><button onclick="addVideoTemplatePreset('News')">📰 News Template</button><button onclick="addVideoTemplatePreset('Gaming')">🎮 Gaming Template</button><button onclick="addVideoTemplatePreset('Wedding')">💍 Wedding Template</button><button onclick="addVideoTemplatePreset('Birthday')">🎂 Birthday Template</button></div>
<div class="timeline-track"><div class="timeline-track-name">📝 TEXT / TITLES</div><div id="textOverlayTimeline" class="timeline" style="min-height:58px"></div></div>
<div class="timeline-track"><div class="timeline-track-name">🖼️ PHOTO OVERLAY</div><div id="imageOverlayTimeline" class="timeline" style="min-height:58px"></div></div>
<div id="overlayStatus" class="status">Text aur photo overlays abhi add nahi hue.</div>
</div>
'''+needle
s=s.replace(needle,insert,1)
# Cut position input
s=s.replace('<label>Trim End (seconds)</label><input id="videoEnd" type="number" value="0" min="0" step="0.1">','<label>Trim End (seconds)</label><input id="videoEnd" type="number" value="0" min="0" step="0.1">\n<label>✂ Split at (seconds) — selected clip ke andar</label><input id="splitAtTime" type="number" value="0" min="0" step="0.1">')
# Edge clean controls after AI background removal panel
needle2='<small>Photo upload karte hi higher-quality AI background removal start hota hai. Pehli baar lagbhag 80 MB model download ho sakta hai; speed device aur internet par depend karti hai.</small>'
edge='''<small>Photo upload karte hi higher-quality AI background removal start hota hai. Pehli baar lagbhag 80 MB model download ho sakta hai; speed device aur internet par depend karti hai.</small>
<div class="panel" style="margin-top:10px"><h4>✨ HD Edge Clean / Hair Refinement</h4>
<label>Edge softness <span id="edgeFeatherLabel">0.5 px</span></label><input id="edgeFeather" type="range" min="0" max="2.5" step="0.1" value="0.5">
<label>Edge contract / halo remove <span id="edgeContractLabel">0%</span></label><input id="edgeContract" type="range" min="0" max="35" step="1" value="0">
<label>Edge smooth <span id="edgeSmoothLabel">50%</span></label><input id="edgeSmooth" type="range" min="0" max="100" step="5" value="50">
<button onclick="refineCurrentPhotoEdges()">✨ Apply HD Edge Clean</button>
<small>Original photo resolution ko 2560 px tak preserve karta hai. Fine hair results source photo aur segmentation mask par depend karte hain.</small></div>'''
s=s.replace(needle2,edge,1)
# Edge settings globals and change mask alpha threshold + feather
s=s.replace('async function runFastBackgroundRemovalNow(inputBlob,onProgress=()=>{},originalBlob=inputBlob){','let edgeFeatherPx=0.5,edgeContractPct=0,edgeSmoothPct=50;\nasync function runFastBackgroundRemovalNow(inputBlob,onProgress=()=>{},originalBlob=inputBlob){',1)
s=s.replace("const v=Math.max(0,Math.min(1,(confidence-0.2)/0.6));\n  const alpha=v*v*(3-2*v);","const low=0.12+(edgeContractPct/100)*0.22;\n  const high=Math.max(low+0.12,0.78-(edgeSmoothPct/100)*0.16);\n  const v=Math.max(0,Math.min(1,(confidence-low)/(high-low)));\n  const smooth=v*v*(3-2*v);\n  const alpha=smooth;",1)
s=s.replace("fctx.filter='blur(0.18px)'","fctx.filter='blur('+Math.max(0,edgeFeatherPx)+'px)'",1)
# add edge clean event code after removeBackground function
needle3="""async function removeBackground(){
if(!photo)return status('Upload a photo first.');
const ok=await makePhotoCutout();if(ok)status('AI background removed. Ab gallery se naya background choose karein.');
}
"""
edgejs=needle3+'''function bindEdgeCleanControls(){
 const bind=(id,fn)=>{const el=E(id);if(el)el.addEventListener('input',()=>fn(Number(el.value)))};
 bind('edgeFeather',v=>{edgeFeatherPx=v;E('edgeFeatherLabel').textContent=v.toFixed(1)+' px'});
 bind('edgeContract',v=>{edgeContractPct=v;E('edgeContractLabel').textContent=v+'%'});
 bind('edgeSmooth',v=>{edgeSmoothPct=v;E('edgeSmoothLabel').textContent=v+'%'});
}
bindEdgeCleanControls();
async function refineCurrentPhotoEdges(){
 if(!photo)return status('Pehle photo upload karein.');
 if(!photoCutout){const ok=await makePhotoCutout();if(!ok)return;}
 // Re-run segmentation using the current edge controls from the untouched original when available.
 status('HD edge clean settings apply karne ke liye original photo se mask dobara banayein.');
 if(!originalPhotoForEdgeClean){status('Original source available nahi. Photo dobara upload karke Edge Clean try karein.');return;}
 try{const result=await runFastBackgroundRemoval(originalPhotoForEdgeClean,()=>{},originalPhotoForEdgeClean);const url=URL.createObjectURL(result),im=new Image();im.onload=()=>{photo=im;draw();snapshot();URL.revokeObjectURL(url);photoCutout=true;status('HD Edge Clean applied. PNG export karein.')};im.src=url;}catch(e){status('Edge Clean failed: '+e.message)}
}
'''
s=s.replace(needle3,edgejs,1)
# keep original source blob when uploaded via photo input: locate file input onchange handler by photoUpload id
# add variable and store when loadImage photo file callback (generic known handler)
s=s.replace('let photoCutout=false;','let originalPhotoForEdgeClean=null;\nlet photoCutout=false;',1)
# photo upload event listener inspect likely E('upload')
# attach capture listener once to photo file input by common IDs at DOM ready
s=s.replace("bindEdgeCleanControls();", "bindEdgeCleanControls();\n['photoUpload','imageUpload','fileInput'].forEach(id=>{const el=E(id);if(el)el.addEventListener('change',e=>{const f=e.target.files&&e.target.files[0];if(f&&f.type.startsWith('image/'))originalPhotoForEdgeClean=f;});});",1)
# add overlay system after timeline variables declaration
s=s.replace('let clips=[],audioClips=[],selected=-1,playing=false,playToken=0,musicEnabled=true,recorder=null,recordParts=[];','let clips=[],audioClips=[],overlayClips=[],selected=-1,playing=false,playToken=0,musicEnabled=true,recorder=null,recordParts=[];\nlet currentExportTime=0;',1)
# add overlay functions before makeMediaClip
needle4='function makeMediaClip(file){'
overlayjs='''function totalTimelineDuration(){return clips.reduce((sum,c)=>sum+Math.max(.1,Number(c.end??c.duration)-Number(c.start||0)),0)}
function overlayTrackRender(){
 const textBox=E('textOverlayTimeline'),imageBox=E('imageOverlayTimeline');if(!textBox||!imageBox)return;textBox.innerHTML='';imageBox.innerHTML='';
 overlayClips.forEach((o,i)=>{const box=o.type==='text'?textBox:imageBox;const card=document.createElement('div');card.className='clip '+(o.type==='image'?'photo':'');card.style.cssText='display:inline-flex;flex-direction:column;gap:3px;min-width:150px;max-width:320px;padding:7px;margin:3px;vertical-align:top;';card.textContent=(o.type==='text'?'📝 ':'🖼️ ')+o.label+' • '+o.start.toFixed(1)+'s / '+o.duration.toFixed(1)+'s';const del=document.createElement('button');del.textContent='✕ Remove';del.onclick=()=>{if(o.url)URL.revokeObjectURL(o.url);overlayClips.splice(i,1);overlayTrackRender();updateOverlayPreview()};card.appendChild(del);box.appendChild(card)});
 if(!overlayClips.some(o=>o.type==='text'))textBox.textContent='Text title track — empty';if(!overlayClips.some(o=>o.type==='image'))imageBox.textContent='Photo / logo overlay track — empty';
}
function addTextOverlay(textOverride,preset){
 const text=String(textOverride??E('overlayTextInput').value).trim();if(!text){E('overlayStatus').textContent='Pehle text likhein.';return}
 const start=Math.max(0,Number(E('overlayTextStart').value)||0),duration=Math.max(.2,Number(E('overlayTextDuration').value)||4);
 overlayClips.push({type:'text',text,label:text.slice(0,28),start,duration,color:E('overlayTextColor').value||'#fff',fontSize:Math.max(14,Math.min(120,Number(E('overlayFontSize').value)||48)),preset:preset||'default'});
 overlayTrackRender();updateOverlayPreview();E('overlayStatus').textContent='Text overlay add hua. Export mein selected timing par dikhega.';
}
function addTitlePreset(name){
 const presets={'YouTube Intro':{text:'WELCOME TO MY CHANNEL',color:'#ffffff',size:58,duration:5},'Subscribe':{text:'👍 LIKE • SHARE • SUBSCRIBE 🔔',color:'#ffdf45',size:42,duration:5},'Lower Third':{text:'YOUR NAME  |  YOUR CHANNEL',color:'#ffffff',size:34,duration:7}};const p=presets[name]||presets['YouTube Intro'];E('overlayTextInput').value=p.text;E('overlayTextColor').value=p.color;E('overlayFontSize').value=p.size;E('overlayTextDuration').value=p.duration;addTextOverlay(p.text,name);
}
function addImageOverlayFromInput(){const f=E('overlayImageUpload').files&&E('overlayImageUpload').files[0];if(!f)return E('overlayStatus').textContent='Photo / PNG / logo select karein.';const url=URL.createObjectURL(f),im=new Image();im.onload=()=>{overlayClips.push({type:'image',url,image:im,file:f,label:f.name,start:Math.max(0,Number(E('overlayImageStart').value)||0),duration:Math.max(.2,Number(E('overlayImageDuration').value)||4),scale:Math.max(5,Math.min(100,Number(E('overlayImageScale').value)||25)),x:.78,y:.78});overlayTrackRender();updateOverlayPreview();E('overlayStatus').textContent='Photo overlay add hua. Ye main video ke upar export hoga.'};im.onerror=()=>E('overlayStatus').textContent='Image load nahi hui.';im.src=url;E('overlayImageUpload').value=''}
function addVideoTemplatePreset(name){
 const map={'YouTube Intro':['WELCOME TO MY CHANNEL','#ffffff',58,0,5],'Vlog':['A DAY IN MY LIFE','#ffffff',48,0,4],'News':['BREAKING NEWS','#ffdf45',54,0,6],'Gaming':['LET’S PLAY!','#45f3ff',60,0,4],'Wedding':['A BEAUTIFUL BEGINNING','#ffffff',48,0,5],'Birthday':['HAPPY BIRTHDAY!','#ffe06b',56,0,5]};const p=map[name]||map['YouTube Intro'];E('overlayTextInput').value=p[0];E('overlayTextColor').value=p[1];E('overlayFontSize').value=p[2];E('overlayTextStart').value=p[3];E('overlayTextDuration').value=p[4];addTextOverlay(p[0],name);E('overlayStatus').textContent=name+' template timeline par add hua.';
}
function updateOverlayPreview(){
 const layer=E('videoOverlayPreview');if(!layer)return;layer.innerHTML='';const localTime=Number(vp.currentTime)||0;const offset=clips.slice(0,Math.max(0,selected)).reduce((sum,c)=>sum+Math.max(.1,Number(c.end??c.duration)-Number(c.start||0)),0);const now=offset+Math.max(0,localTime-(Number(clips[selected]?.start)||0));
 overlayClips.filter(o=>now>=o.start&&now<=o.start+o.duration).forEach(o=>{if(o.type==='text'){const d=document.createElement('div');d.textContent=o.text;d.style.cssText=`position:absolute;left:50%;top:${o.preset==='Lower Third'?'82%':'15%'};transform:translateX(-50%);font:bold ${Math.min(7,Math.max(1,o.fontSize/7))}vh Arial,sans-serif;color:${o.color};text-shadow:2px 3px 5px #000,0 0 8px #000;text-align:center;width:92%;`;layer.appendChild(d)}else{const im=document.createElement('img');im.src=o.url;im.style.cssText=`position:absolute;left:${o.x*100}%;top:${o.y*100}%;width:${o.scale}%;max-height:55%;object-fit:contain;transform:translate(-50%,-50%);`;layer.appendChild(im)}});
}
E('videoPlayer').addEventListener('timeupdate',updateOverlayPreview);
function drawTimelineOverlays(ctx,time,width,height){
 overlayClips.forEach(o=>{if(time<o.start||time>o.start+o.duration)return;const alpha=Math.min(1,(time-o.start)/.18,(o.start+o.duration-time)/.18);ctx.save();ctx.globalAlpha=Math.max(.0,alpha);
 if(o.type==='text'){ctx.textAlign='center';ctx.textBaseline='middle';ctx.font=`bold ${o.fontSize}px Arial`;ctx.lineWidth=Math.max(3,o.fontSize*.09);ctx.strokeStyle='rgba(0,0,0,.88)';ctx.strokeText(o.text,width/2,o.preset==='Lower Third'?height*.86:height*.15,width*.9);ctx.fillStyle=o.color;ctx.fillText(o.text,width/2,o.preset==='Lower Third'?height*.86:height*.15,width*.9)}
 else if(o.image){const w=width*o.scale/100,h=w*(o.image.naturalHeight/o.image.naturalWidth),x=width*o.x-w/2,y=height*o.y-h/2;ctx.drawImage(o.image,x,y,w,h)}ctx.restore()});
}

'''+needle4
s=s.replace(needle4,overlayjs,1)
# Add split time sync, fix split logic
s=s.replace("E('videoSpeed').onchange=()=>vp.playbackRate=Number(E('videoSpeed').value);","E('videoSpeed').onchange=()=>vp.playbackRate=Number(E('videoSpeed').value);\nvp.addEventListener('timeupdate',()=>{if(selected>=0&&clips[selected]&&clips[selected].type==='video')E('splitAtTime').value=vp.currentTime.toFixed(2)});",1)
old=""" const t=c.type==='image'
  ? Number(prompt('Photo ko kitne seconds par cut karna hai?',String(((end||c.duration)-c.start)/2)))
  : vp.currentTime;
 if(!Number.isFinite(t)||t<=c.start+.1||t>=end-.1)return alert('Playhead ko clip ke beech mein rakhein, phir Cut dabayein.');"""
new=""" let t=Number(E('splitAtTime')?.value);
 if(c.type==='video'&&(!Number.isFinite(t)||t<=c.start+.1||t>=end-.1))t=Number(vp.currentTime);
 if((!Number.isFinite(t)||t<=c.start+.1||t>=end-.1)&&end-c.start>.2)t=c.start+(end-c.start)/2;
 if(!Number.isFinite(t)||t<=c.start+.05||t>=end-.05)return alert('Clip bahut chhota hai ya split position invalid hai.');"""
s=s.replace(old,new,1)
s=s.replace("E('videoStatus').textContent='Clip cut ho gaya. Dono parts timeline mein hain. Play Timeline dabayein; playback selected part se aage chalega.';","E('videoStatus').textContent='Clip cut ho gaya. Dono alag clips ban gaye. Split position: '+t.toFixed(2)+' sec.';",1)
# click on clip to select updates split field
s=s.replace("selected=i;let c=clips[i];E('clipTransition').value=c.transition||'none';vp.pause();","selected=i;let c=clips[i];E('clipTransition').value=c.transition||'none';vp.pause();E('splitAtTime').value=Number(c.start||0).toFixed(2);",1)
# update overlays in export frame drawFrame and timeline time accounting
s=s.replace("const drawFrame=(source,alpha=1)=>{drawBackground();ox.globalAlpha=Math.max(0,Math.min(1,alpha));", "const drawFrame=(source,alpha=1)=>{drawBackground();ox.globalAlpha=Math.max(0,Math.min(1,alpha));",1)
s=s.replace("ox.globalAlpha=1;drawTitle()};", "ox.globalAlpha=1;drawTitle();drawTimelineOverlays(ox,currentExportTime,out.width,out.height)};",1)
s=s.replace("for(const c of clips){\n   if(c.type==='image'){", "let timelineOffset=0;\n  for(const c of clips){\n   const clipDuration=Math.max(.1,Number(c.end??c.duration)-Number(c.start||0));\n   if(c.type==='image'){",1)
s=s.replace("const duration=Math.max(.2,((Number(c.end)||Number(c.duration)||3)-(Number(c.start)||0))/rate),began=performance.now();\n    await new Promise(resolve=>{const tick=()=>{const elapsed=(performance.now()-began)/1000,fade=", "const duration=Math.max(.2,clipDuration/rate),began=performance.now();\n    await new Promise(resolve=>{const tick=()=>{const elapsed=(performance.now()-began)/1000;currentExportTime=timelineOffset+elapsed*rate;const fade=",1)
s=s.replace("vp.oncanplay=async()=>{try{await vp.play();const endAt=Number(c.end)||vp.duration;const tick=()=>{const now=vp.currentTime,fade=", "vp.oncanplay=async()=>{try{await vp.play();const endAt=Number(c.end)||vp.duration;const tick=()=>{const now=vp.currentTime;currentExportTime=timelineOffset+Math.max(0,now-(Number(c.start)||0));const fade=",1)
# after each loop clip end increment offset: identify end loop before localRecorder.stop
s=s.replace("   }\n  }\n  localRecorder.stop();await stopped;", "   }\n   timelineOffset+=clipDuration;\n  }\n  localRecorder.stop();await stopped;",1)
# clear overlays on clear project
s=s.replace("clips=[];audioClips.forEach(a=>URL.revokeObjectURL(a.url));audioClips=[];renderAudioTimeline();selected=-1;", "clips=[];audioClips.forEach(a=>URL.revokeObjectURL(a.url));audioClips=[];overlayClips.forEach(o=>{if(o.url)URL.revokeObjectURL(o.url)});overlayClips=[];overlayTrackRender();renderAudioTimeline();selected=-1;",1)
# add overlay timeline render after functions exist (after renderAudioTimeline call initial)
s=s.replace("function makeMediaClip(file){", "overlayTrackRender();\nfunction makeMediaClip(file){",1)
# Update transformation billing message more understandable
s=s.replace("status.textContent='AI generation failed: '+msg+'. Check: HF token with Inference Providers permission, available credits/provider access, internet connection, and try a JPG/PNG photo under 10 MB.';", "status.textContent=(/3D Secure|monthly Inference Providers credits|pre-paid credits|billing|payment/i.test(msg)?'Hugging Face billing required: account mein payment method verify karein ya prepaid Inference credits kharidein. Is account par available credits ke bina FLUX AI generation nahi chalega. ':'AI generation failed: '+msg+'. ' )+'Check: HF token with Inference Providers permission, provider access, internet connection, and JPG/PNG photo under 10 MB.';",1)
p.write_text(s)
