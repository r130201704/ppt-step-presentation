// Run: node record.cjs <path-to-ppt-step-presentation>     (Playwright, Edge, FFmpeg)
// Uses the offline sample from v1.1.0, commit 6e99b88. Controls and frames are rendered by the player.
// The cursor and click halo are recording annotations. Autoplay footage runs at 1.65x.
const {chromium}=require('playwright');
const {execFileSync}=require('node:child_process');
const path=require('node:path'),fs=require('node:fs'),os=require('node:os');
const {pathToFileURL}=require('node:url');
const root=path.resolve(process.argv[2]||path.join(__dirname,'..'));
const file=path.join(root,'examples/rain.ppt.html');
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'slides-demo-'));
const gif=path.join(__dirname,'demo.gif');
const fps=12, frames=156;
const ready=(x,why)=>{if(!x)throw new Error(why)};
(async()=>{
 console.log('Check frames in '+tmp);
 const browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL||'msedge',args:['--disable-gpu-rasterization']});
 const errors=[];
 try {
 const p=await browser.newPage({viewport:{width:976,height:662},offline:true,locale:'en-US',reducedMotion:'no-preference'});
 p.on('pageerror',e=>errors.push(e.message));
 p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
 await p.clock.install({time:new Date('2025-01-01T10:00:00Z')});
 await p.clock.pauseAt(new Date('2025-01-01T10:01:00Z'));
 await p.goto(pathToFileURL(file).href+'?lang=en#ppt-3-1');
 await p.evaluate(()=>document.fonts.ready);
 await p.clock.runFor(1650);
 await p.keyboard.press('f');
 await p.waitForFunction(()=>!!document.fullscreenElement,null,{polling:80,timeout:3500});
 await p.clock.runFor(120);
 await p.evaluate(()=>{
   let el=document.createElement('div');el.id='record-cursor';el.style.cssText='position:fixed;left:0;top:0;width:1px;height:1px;pointer-events:none;z-index:2147483647;';
   el.innerHTML='<div style="position:absolute;border:3px solid #ffbd38;border-radius:50%;width:42px;height:42px;top:-21px;left:-21px;background:#ffb60033"></div><svg width="26" height="32" viewBox="0 0 26 32" style="position:absolute;left:-2px;top:-2px;filter:drop-shadow(0px 1px 1px #002021aa)"><path d="M2 2 L23 17 L14 18 L19 28 L13 30 L9 20 L2 26 Z" fill="#fff" stroke="#092124" stroke-width="2" stroke-linejoin="round"/></svg>';
   document.fullscreenElement.append(el);
 });
 let x=0,y=0;
 const state=()=>p.evaluate(()=>{let a=document.getElementById('app');return [a.dataset.mode,a.dataset.page,a.dataset.step,a.dataset.running,document.documentElement.lang,document.getElementById('clock').textContent,document.documentElement.scrollHeight]});
 const target=async id=>{const box=await p.locator('#'+id).boundingBox();ready(box,id+' hidden');return [box.x+box.width*(id==='language'?0.90:0.78),box.y+box.height*0.75]};
 const route=[{at:11,what:'next',travel:7},{at:40,what:'swap',travel:10},{at:51,what:'play',travel:6},{at:99,what:'language',travel:12}];
 for(let i=0;i<frames;i++){
  let active=route.find(op=>i>=op.at-op.travel&&i<=op.at+4);
  if(active && i===active.at-active.travel){
    active.dest=await target(active.what);
    if(i===4){x=active.dest[0]+72;y=active.dest[1]-27}
    active.origin=[x,y];
  }
  if(active&&i<=active.at){
    const u=(i-active.at+active.travel)/active.travel,s=u*u*(3-2*u);
    x=active.origin[0]+(active.dest[0]-active.origin[0])*s;
    y=active.origin[1]+(active.dest[1]-active.origin[1])*s;
    await p.mouse.move(x,y);
  }
  if(active&&i===active.at){
    if(active.what==='language'){
      const before=await state();
      await p.selectOption('#language','zh-CN');
      let after=await state();
      ready(after[4]==='zh-CN'&&before[5]===after[5]&&before[2]===after[2],'language switch');
    } else await p.mouse.click(x,y);
  }
  const age=active?i-active.at:-1;
  const show=!!active;
  await p.evaluate(({x,y,show,age})=>{
    const el=document.querySelector('#record-cursor');
    el.style.display=show?'block':'none';el.style.transform='translate('+x+'px,'+y+'px)';
    const h=el.firstElementChild; h.style.opacity=age<0?0:1-age/5; h.style.transform='scale('+(0.50+Math.max(age,0)*0.31)+')';
  },{x,y,show,age});
  await p.clock.runFor(i>=51?138:83);
  if([0,15,42,53,97,101,154].includes(i)){
    let s=await state();console.log(i,s.join(' | '));
    ready(s[1]==='3' && (i!==15||s[2]==='2') && (i<42||s[0]==='film') && (i<53||s[3]==='film') && (i!==154||s[2]==='3'),'action failed');
  }
  await p.screenshot({path:path.join(tmp,'f'+String(i).padStart(3,'0')+'.png'),timeout:5000});
 }
 ready(!errors.length,errors.join('; '));
 }finally{await browser.close()}
 const ff=(...args)=>execFileSync('ffmpeg',['-v','error','-xerror','-y',...args],{stdio:'inherit'});
 const framesIn=['-framerate',String(fps),'-i',path.join(tmp,'f%03d.png')];
 const pal=path.join(tmp,'palette.png');
 ff(...framesIn,'-vf','palettegen=max_colors=256:stats_mode=full','-frames:v','1','-update','1',pal);
 ff(...framesIn,'-i',pal,'-lavfi','[0:v][1:v]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle','-loop','0',gif);
 ff('-i',gif,'-f','null','-');
 ff('-i',gif,'-vf','fps=1,scale=388:-1,tile=3x5','-frames:v','1','-update','1',path.join(tmp,'sheet.png'));
 ff('-i',gif,'-vf','scale=800:-1','-update','1',path.join(tmp,'end.png'));
 console.log(fs.statSync(gif).size+' bytes');
 console.log(execFileSync('ffprobe',['-v','error','-show_entries','stream=width,height,nb_frames,duration','-of','csv',gif]).toString());
})().catch(e=>{console.error(e);process.exitCode=1});
