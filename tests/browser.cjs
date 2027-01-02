// Optional end-to-end tests. Only the release maintainer needs Playwright.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { pathToFileURL } = require('node:url');
const root = path.resolve(__dirname, '..');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'deck-check-'));
const launch = process.env.BROWSER_CHANNEL ? { channel: process.env.BROWSER_CHANNEL } : {};
const python = process.env.PYTHON || 'python';
const errors = [];

function build(story, name) {
  execFileSync(python, ['-B', path.join(root,'scripts/build.py'), story, '--out', tmp, '--name', name]);
  for (const mode of ['ppt', 'film']) {
    const base = name + '.' + mode;
    fs.mkdirSync(path.join(tmp,base));
    fs.renameSync(path.join(tmp, base+'.html'), path.join(tmp,base,'only.html'));
  }
}
function fixture() {
  const wav = Buffer.alloc(44 + 16000);
  wav.write('RIFF'); wav.writeUInt32LE(wav.length-8,4); wav.write('WAVEfmt ',8);
  wav.writeUInt32LE(16,16); wav.writeUInt16LE(1,20); wav.writeUInt16LE(1,22);
  wav.writeUInt32LE(8000,24); wav.writeUInt32LE(16000,28);
  wav.writeUInt16LE(2,32); wav.writeUInt16LE(16,34);
  wav.write('data',36); wav.writeUInt32LE(16000,40);
  fs.writeFileSync(path.join(tmp,'test.wav'),wav);
  const art = "<circle cx='320' cy='230' r='60' fill='#fd9'/>";
  const pages = [1,2].map(k => ({
    title:'Page '+k,
    steps:[{label:'A',caption:'Start',seconds:0.5}, {label:'B',caption:'Move',audio:'test.wav'}],
    layers:[
      {from:1,alt:'origin',enter:'none',svg:art},
      {from:2,alt:'motion',enter:'none',svg:art,motion:{dx:400,dy:0,seconds:1,scale:2}}
    ]
  }));
  const file=path.join(tmp,'fixture.json');
  fs.writeFileSync(file,JSON.stringify({title:'Test', pages}));
  build(file,'fixture');
}
// Exercise actual standalone files with no network and no translation service.
async function checkLanguages(browser) {
  const story=JSON.parse(fs.readFileSync(path.join(root,'examples/story.json'),'utf8'));
  const codes=[story.locale,...Object.keys(story.translations)];
  assert.equal(codes.length,10);
  const context=await browser.newContext({offline:true,locale:'de-DE',viewport:{width:1280,height:720}});
  const p=await context.newPage();
  p.setDefaultTimeout(8000);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,140))});
  p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url())) errors.push('Network request')});
  const url=mode=>pathToFileURL(path.join(tmp,mode,'only.html')).href;
  const step=async()=>p.evaluate(()=>[document.querySelector('#app').dataset.page,
    document.querySelector('#app').dataset.step,document.querySelector('#seek').value]);
  const language=()=>p.locator('html').getAttribute('lang');
  for(const mode of ['rain.ppt','rain.film']){
    await p.goto(url(mode));
    assert.equal(await language(),'de');
    await p.emulateMedia({reducedMotion:'reduce'});
    const counter=await p.evaluate(async codes=>{
      const $=id=>document.getElementById(id);
      const data=JSON.parse($('story').textContent);
      const check=(v,key)=>{if(!v)throw Error(key+' @ '+document.documentElement.lang+' '+$('app').dataset.page+'/'+$('app').dataset.step)};
      const frame=()=>new Promise(resolve=>requestAnimationFrame(resolve));
      const opts=Array.from($('language').options,o=>o.value);
      check(codes.length===opts.length&&codes.every(code=>opts.includes(code)),'picker');
      const controlNames=new Set();
      let n=0;
      for(const code of codes){
        $('language').value=code;
        $('language').dispatchEvent(new Event('change'));
        check(document.documentElement.lang===code&&$('source').hidden,'content locale');
        const dict=data.translations[code];
        const tr=s=>dict?dict[s]:s;
        controlNames.add($('language').getAttribute('aria-label')+' '+$('next').textContent);
        check($('name').textContent===tr(data.title)&&$('subtitle').textContent===tr(data.subtitle),'deck');
        let t=0;
        for(const [a,pg] of data.pages.entries()){
          for(const [b,s] of pg.steps.entries()){
            if($('app').dataset.mode==='ppt'){
              if(!b){$('page').value=String(a);$('page').dispatchEvent(new Event('change'))}
              else $('next').click();
            }else{
              $('seek').value=t+s.seconds-.01;
              $('seek').dispatchEvent(new Event('input'));
            }
            t+=s.seconds;
            await frame();
            check($('title').textContent===tr(pg.title)&&$('chapter').textContent===tr(pg.chapter),'page');
            check($('caption').textContent===tr(s.caption),'caption');
            check($('notes-body').textContent===tr(s.notes),'notes');
            check($('steps').querySelector('[aria-current]').textContent.endsWith(tr(s.label)),'label');
            const media=pg.layers.filter(l=>l.from<=b+1&&l.to>=b+1);
            for(const l of media)check($('drawing').getAttribute('aria-label').includes(tr(l.alt)),'alt');
            const expected=media.flatMap(l=>Array.from(new DOMParser().parseFromString(
              '<svg xmlns="http://www.w3.org/2000/svg">'+l.svg+'</svg>','image/svg+xml').querySelectorAll('text'),e=>tr(e.textContent)));
            const visible=Array.from($('drawing').querySelectorAll('text')).filter(e=>e.getBoundingClientRect().width>0);
            check(JSON.stringify(visible.map(e=>e.textContent))===JSON.stringify(expected),'SVG labels');
            const area=$('drawing').getBoundingClientRect();
            for(const node of visible){
              const r=node.getBoundingClientRect();
              check(r.left>=area.left-1&&r.right<=area.right+1&&r.top>=area.top-1&&r.bottom<=area.bottom+1,'outside drawing');
              check(node.getComputedTextLength()<=Number(node.dataset.fit)+1,'label overflow');
            }
            n++;
          }
        }
        dispatchEvent(new Event('beforeprint'));
        check($('print').querySelector('h2').textContent.includes(tr(data.pages[0].title)),'print');
        dispatchEvent(new Event('afterprint'));
      }
      check(controlNames.size===codes.length,'player translations');
      return n;
    },codes);
    assert.equal(counter,100);
    console.log('PASS',mode,'10 languages x 10 steps, controls, subtitles, text in diagrams, notes and print');
    await p.reload();
    assert.equal(await language(),codes.at(-1));
    // Both copies may share the preference when opened under the same origin.
    await p.selectOption('#language','de');
    await p.emulateMedia({reducedMotion:'no-preference'});
  }
  await p.goto(url('rain.film')+'?lang=zh-Hant#film-2-2');
  assert.equal(await language(),'zh-TW');
  await p.locator('#seek').evaluate(el=>{el.value=36.5;el.dispatchEvent(new Event('input'))});
  const paused=await step();
  await p.click('#full');await p.waitForFunction(()=>!!document.fullscreenElement);
  await p.selectOption('#language','ja');
  assert.deepEqual(await step(),paused);
  assert(await p.evaluate(()=>!!document.fullscreenElement));
  await p.click('#full');await p.waitForFunction(()=>!document.fullscreenElement);
  await p.click('#play');await p.waitForFunction(()=>+document.querySelector('#seek').value>36.65);
  const before=+(await step())[2];
  await p.selectOption('#language','es');
  assert.equal(await p.getAttribute('#app','data-running'),'film');
  await p.waitForFunction(t=>+document.querySelector('#seek').value>t,before);
  await p.click('#play');
  assert.equal(await language(),'es');
  await p.goto(url('fixture.ppt')+'?lang=pt-PT');
  assert.equal(await language(),'pt-BR');
  assert(await p.isVisible('#source'));
  assert.equal(await p.textContent('#caption'),'Start');
  assert.deepEqual(errors,[]);
  await context.close();
  console.log('PASS language preferences, URL override, fullscreen, playback continuity and original text fallback');
}


async function check(browser) {
  const context = await browser.newContext({offline:true,locale:'zh-CN',viewport:{width:1280,height:720}});
  const p = await context.newPage();
  p.setDefaultTimeout(5500);
  p.on('pageerror',e=>errors.push(e.message));
  p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,160))});
  p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url())) errors.push('Network request')});
  const click = id=>p.locator('#'+id).click();
  const key = k=>p.keyboard.press(k);
  const load = async base=>{
    await p.goto(pathToFileURL(path.join(tmp,base,'only.html')).href);
    await p.waitForSelector('#drawing > g');
    assert.equal(await p.getAttribute('#app','data-mode'),base.split('.')[1]);
  };
  const pos=()=>p.evaluate(()=>{const d=document.querySelector('#app').dataset;return [+d.page,+d.step]});
  const running=v=>p.waitForSelector('#app[data-running="'+v+'"]');
  const time=async()=>+(await p.locator('#seek').inputValue());
  const seek=t=>p.locator('#seek').evaluate((el,t)=>{el.value=t;el.dispatchEvent(new Event('input'))},t);
  const art=()=>p.locator('#drawing').screenshot();
  // Chromium may round antialiased edge colors by one unit after compositing.
  // Require the same SVG scene and bound the difference of every color channel.
  async function sameFrame(ref,svg) {
    assert.equal(await p.locator('#drawing').innerHTML(),svg);
    const actual=await art();
    if(ref.equals(actual))return;
    const delta=await p.evaluate(async encoded=>{
      const arrays=[];
      for(const s of encoded){
        const bytes=Uint8Array.from(atob(s),c=>c.charCodeAt(0));
        const bitmap=await createImageBitmap(new Blob([bytes],{type:'image/png'}));
        const canvas=new OffscreenCanvas(bitmap.width,bitmap.height),ctx=canvas.getContext('2d');
        ctx.drawImage(bitmap,0,0);
        arrays.push(ctx.getImageData(0,0,bitmap.width,bitmap.height).data);
      }
      const [a,b]=arrays;
      if(a.length!==b.length)return Infinity;
      let max=0;
      for(let i=0;i<a.length;i++)max=Math.max(max,Math.abs(a[i]-b[i]));
      return max;
    },[ref.toString('base64'),actual.toString('base64')]);
    assert(delta<=2,'Frame pixel difference '+delta);
  }
  const story=JSON.parse(fs.readFileSync(path.join(root,'examples/story.json'),'utf8'));
  const all=story.pages.flatMap((pg,i)=>pg.steps.map((s,j)=>({s,at:[i+1,j+1]})));
  await load('rain.ppt');
  await p.emulateMedia({reducedMotion:'reduce'});
  assert(await p.isDisabled('#back'));
  let prior;
  for(const [i,row] of all.entries()) {
    if(i)await key('ArrowRight');
    assert.deepEqual(await pos(),row.at);
    assert.equal(await p.textContent('#caption'),row.s.caption);
    assert.equal(await p.textContent('#notes-body'),row.s.notes||row.s.caption);
    const shot=await art();
    assert(shot.length>2500 && !shot.equals(prior||Buffer.alloc(0)), 'No change at '+row.at);
    prior=shot;
  }
  assert(await p.isDisabled('#next'));
  for(let i=all.length-2;i>=0;i--){await key('ArrowLeft');assert.deepEqual(await pos(),all[i].at)}
  await key('PageDown');assert.deepEqual(await pos(),[2,1]);
  await key('PageUp');assert.deepEqual(await pos(),[1,1]);
  await key('Space');assert.deepEqual(await pos(),[1,2]);
  await p.keyboard.down('ArrowRight');await p.keyboard.down('ArrowRight');await p.keyboard.up('ArrowRight');
  assert.deepEqual(await pos(),[1,3]);
  await click('next');assert.deepEqual(await pos(),[2,1]);
  await click('back');assert.deepEqual(await pos(),[1,3]);
  await click('next-page');await click('next');
  await click('full');await p.waitForFunction(()=>!!document.fullscreenElement);
  assert.deepEqual(await pos(),[2,2]);
  await click('full');await p.waitForFunction(()=>!document.fullscreenElement);
  assert.deepEqual(await pos(),[2,2]);
  await click('speaker');assert(await p.isVisible('#notes'));
  await key('Escape');assert(await p.isHidden('#notes'));
  await click('reset');assert.deepEqual(await pos(),[2,1]);
  await p.selectOption('#page','2');assert.deepEqual(await pos(),[3,1]);
  await key('Home');assert.deepEqual(await pos(),[1,1]);
  await key('End');assert.deepEqual(await pos(),[3,1]);
  await p.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));
  assert.equal(await p.locator('#print section').count(),all.length);
  await p.evaluate(()=>window.dispatchEvent(new Event('afterprint')));
  console.log('PASS manual, reverse, boundaries, captions, notes, print, fullscreen and keys');
  await p.emulateMedia({reducedMotion:'no-preference'});
  await load('rain.film');
  await running('paused');
  const start=await art();
  assert(start.length>2500);
  await click('play');await p.waitForFunction(()=>+document.querySelector('#seek').value>.35);
  await click('play');await running('paused');
  await p.waitForTimeout(110);
  const paused=await time(),freeze=await art(),frozenSVG=await p.locator('#drawing').innerHTML();
  assert(!start.equals(freeze));
  await p.waitForTimeout(190);
  assert.equal(await time(),paused);await sameFrame(freeze,frozenSVG);
  let t=0;
  for(const row of all){
    await seek(t+.1);
    assert.deepEqual(await pos(),row.at);
    assert.equal(await p.textContent('#caption'),row.s.caption);
    const early=await art();
    await seek(t+row.s.seconds-.1);
    assert(!early.equals(await art()),'Static step '+row.at);
    t+=row.s.seconds;
  }
  await seek(36.5);await p.waitForTimeout(110);const frame=await art(),where=await pos(),snapshot=await p.locator('#drawing').innerHTML();
  await click('swap');assert.deepEqual(await pos(),where);
  await click('swap');assert.equal(await time(),36.5);
  await p.waitForTimeout(110);await sameFrame(frame,snapshot);
  await seek(t-.3);await click('play');await running('paused');
  assert.equal(await time(),t);assert(await p.isDisabled('#next'));
  await click('play');await running('film');assert.deepEqual(await pos(),[1,1]);
  await seek(26);await p.waitForTimeout(100);assert.deepEqual(await pos(),[2,1]);
  await click('play');
  for(const mode of ['film','ppt']){
    if(mode==='ppt')await click('swap');
    for(const [width,height] of [[320,640],[390,844],[844,390],[1280,720],[1920,1080]]){
      await p.setViewportSize({width,height});await p.waitForTimeout(130);
      const [w,h]=await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight]);
      assert(w<=width+1 && h<=height+1,mode+' layout '+[width,height]+' -> '+[w,h]);
      if(width===390){await click('zoom');assert(await p.locator('#visual').evaluate(el=>el.scrollWidth>el.clientWidth));await click('zoom')}
    }
  }
  console.log('PASS isolated playback, animated steps, seek, pause, mode roundtrip, replay and viewports');
  await load('fixture.film');
  await click('play');
  await p.waitForFunction(()=>document.querySelector('#sound').currentTime>.14);
  const [clock,voice]=await p.evaluate(()=>[+document.querySelector('#seek').value,document.querySelector('#sound').currentTime]);
  assert(Math.abs(clock-.5-voice)<.12);
  await click('play');assert(await p.locator('#sound').evaluate(el=>el.paused));
  await seek(1);
  const factor=await p.locator('#drawing > g').nth(1).locator(':scope > g').evaluate(el=>el.style.transform);
  assert.equal(factor,'scale(1.5)');
  await click('play');await running('paused');
  assert.equal(await time(),3);
  assert.deepEqual(await pos(),[2,2]);
  assert.equal(await p.textContent('#notice'),'');
  await load('fixture.ppt');
  await click('auto');await running('page');await running('paused');
  assert.deepEqual(await pos(),[1,2]);
  await click('next');assert.deepEqual(await pos(),[2,1]);
  await click('voice');await click('next');await running('step');await running('paused');
  assert.deepEqual(await pos(),[2,2]);
  assert.deepEqual(errors,[]);
  console.log('PASS WAV clock, timed scaling, auto cross-page, stop at page, narration and no external requests');
}
(async()=>{
  let b;
  try {
    build(path.join(root,'examples/story.json'),'rain');
    fixture();
    // Use a consistent rasterizer for pixel comparisons across redraws.
    b=await chromium.launch({...launch,args:['--disable-gpu-rasterization']});
    console.log('Chromium',b.version());
    await check(b);
    await checkLanguages(b);
  } finally {
    if(b)await b.close();
    fs.rmSync(tmp,{recursive:true,force:true});
  }
})().catch(err=>{console.error(err);process.exitCode=1});
