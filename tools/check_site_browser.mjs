import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import {spawn} from 'node:child_process';
const root=path.resolve(process.argv[2] || '_site');
const evidence=path.resolve(process.argv[3] || 'output/site-browser');fs.mkdirSync(evidence,{recursive:true});
const mime={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.png':'image/png','.svg':'image/svg+xml','.drawio':'application/xml','.json':'application/json'};
const server=http.createServer((req,res)=>{let name;try{name=decodeURIComponent(new URL(req.url,'http://local').pathname)}catch{res.writeHead(400);res.end();return}let file=path.resolve(root,'.'+name);if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403);res.end();return}if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');if(!fs.existsSync(file)){res.writeHead(404);res.end('Not found');return}res.setHeader('Content-Type',mime[path.extname(file)]||'application/octet-stream');fs.createReadStream(file).pipe(res)});
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
const origin=`http://127.0.0.1:${server.address().port}`;
const profile=fs.mkdtempSync(path.join(evidence,'profile-'));
const chrome=spawn(process.env.CHROME_BIN || 'google-chrome',['--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--remote-debugging-port=0',`--user-data-dir=${profile}`,'--no-first-run','--no-default-browser-check','--disable-background-networking','about:blank'],{stdio:'ignore'});
let ws;const report={pages:[],interactions:[],errors:[]};
const pause=ms=>new Promise(r=>setTimeout(r,ms));
function assert(test,message){if(!test)throw new Error(message)}
try{
 for(let i=0;!fs.existsSync(path.join(profile,'DevToolsActivePort'));i++){if(i>100)throw Error('Chrome not ready');await pause(100)}
 const port=fs.readFileSync(path.join(profile,'DevToolsActivePort'),'utf8').split('\n')[0];
 const pages=await(await fetch(`http://127.0.0.1:${port}/json`)).json();
 ws=new WebSocket(pages.find(p=>p.type==='page').webSocketDebuggerUrl);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j});
 let next=1;const requests=new Map();
 ws.onmessage=event=>{const m=JSON.parse(event.data);if(m.id){const p=requests.get(m.id);if(p){requests.delete(m.id);m.error?p.reject(Error(JSON.stringify(m.error))):p.resolve(m.result)}}else if(m.method==='Runtime.exceptionThrown')report.errors.push(m.params.exceptionDetails.text)};
 const send=(method,params={})=>new Promise((resolve,reject)=>{const id=next++;requests.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}))});
 await send('Page.enable');await send('Runtime.enable');
 const evaluate=async expression=>{const r=await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true,userGesture:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);return r.result.value};
 let navigation=0;
 async function navigate(url,width=1440,height=1100,mobile=false){
  await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});const target=new URL(url,origin);const token=String(++navigation);target.searchParams.set('__ui',token);await send('Page.navigate',{url:target.href});
  for(let i=0;i<100;i++){if(await evaluate(`document.readyState === 'complete' && Boolean(document.querySelector('.site-header')) && (new URL(location.href).searchParams.get('__ui')===${JSON.stringify(token)} || location.pathname.includes('/bpmn/handbook/') && ${JSON.stringify(url.includes('#quy-tac-omg'))})`))break;await pause(100)}
  await evaluate(`Promise.all([...document.images].map(img=>{img.loading='eager';return img.complete?Promise.resolve():new Promise(resolve=>{img.onload=resolve;img.onerror=resolve;setTimeout(resolve,5000)})}))`);
  await pause(80);
 }
 async function screenshot(file){const r=await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});fs.writeFileSync(path.join(evidence,file),Buffer.from(r.data,'base64'))}
 const routes=['/','/guide/','/skills/bpmn-drawio/','/skills/usecase-drawio/','/skills/state-drawio/','/skills/cfg-drawio/','/skills/architecture-drawio/','/skills/sequence-drawio/','/bpmn/handbook/'];
 for(const route of routes){
  await navigate(route);const state=await evaluate(`({title:document.title,h1:document.querySelectorAll('h1').length,overflow:document.documentElement.scrollWidth>innerWidth+1,missing:[...document.images].filter(i=>i.hasAttribute('src')&&(!i.complete||i.naturalWidth===0)).map(i=>i.getAttribute('src'))})`);
  assert(state.h1===1,route+' should have one h1');assert(!state.overflow,route+' desktop overflow');assert(!state.missing.length,route+' missing images');report.pages.push({route,viewport:'desktop',...state});
 }
 await navigate('/bpmn/handbook/');
 assert(await evaluate(`(()=>{const input=document.getElementById('ruleSearch');input.value='timer';window.filterRules();const rows=[...document.querySelectorAll('.rule-row')];return rows.some(r=>!r.hidden)&&rows.some(r=>r.hidden)})()`),'BPMN rule filter failed');
 report.interactions.push('bpmn_handbook_filter');
 await navigate('/');await screenshot('01-home-desktop.png');
 await evaluate(`document.querySelector('[data-search]').value='trang thai';document.querySelector('[data-search]').dispatchEvent(new Event('input',{bubbles:true}))`);
 assert(await evaluate(`document.querySelectorAll('[data-card]:not([hidden])').length`)===1,'Accent-insensitive search failed');
 await evaluate(`document.querySelector('[data-search]').value='no-match-123';document.querySelector('[data-search]').dispatchEvent(new Event('input',{bubbles:true}))`);
 assert(await evaluate(`!document.querySelector('[data-empty]').hidden`),'Empty search state failed');
 await evaluate(`document.querySelector('[data-reset]').click()`);assert(await evaluate(`document.querySelectorAll('[data-card]:not([hidden])').length`)===6,'Reset search failed');report.interactions.push('search_accent_empty_reset');
 await navigate('/skills/cfg-drawio/');
 await evaluate(`document.querySelector('#example-2 [data-image]').click()`);assert(await evaluate(`document.querySelector('dialog').open`),'Lightbox failed');
 await evaluate(`document.querySelector('[data-zoom-in]').click()`);assert(await evaluate(`document.querySelector('[data-zoom-level]').textContent`)==='125%','Zoom failed');
 await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});await pause(50);
 assert(await evaluate(`!document.querySelector('dialog').open && document.activeElement.matches('[data-image]')`),'Escape/focus restore failed');report.interactions.push('lightbox_zoom_escape_focus');
 assert(await evaluate(`(async()=>{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async text=>{window.__copy=text}}});document.querySelector('[data-copy]').click();await new Promise(r=>setTimeout(r,10));return window.__copy.includes('doctor.py')&&document.querySelector('[data-copy-status]').textContent.includes('Đã sao chép')})()`),'Copy command failed');report.interactions.push('copy_command_with_isolated_clipboard_stub');
 await evaluate(`document.getElementById('example-2').scrollIntoView({behavior:'instant',block:'center'})`);await screenshot('02-cfg-desktop.png');
 for(const route of routes){await navigate(route,390,1000,true);const overflow=await evaluate('document.documentElement.scrollWidth>innerWidth+1');assert(!overflow,route+' mobile overflow');report.pages.push({route,viewport:'390px',overflow})}
 await navigate('/',390,1000,true);await evaluate(`document.querySelector('[data-menu]').click()`);assert(await evaluate(`document.querySelector('[data-menu]').getAttribute('aria-expanded')==='true' && getComputedStyle(document.querySelector('[data-navigation]')).display==='flex'`),'Mobile menu failed');await evaluate(`document.querySelector('[data-menu]').click()`);await screenshot('03-home-mobile.png');report.interactions.push('mobile_menu');
 await navigate('/skills/cfg-drawio/',390,1000,true);await evaluate(`document.querySelector('#example-2').scrollIntoView({behavior:'instant',block:'center'})`);await screenshot('04-cfg-mobile.png');
 await navigate('/#quy-tac-omg');assert(await evaluate('location.pathname.includes("/bpmn/handbook/")'),'Legacy bookmark redirect failed');report.interactions.push('legacy_bpmn_bookmark_redirect');
 assert(!report.errors.length,'Browser JS errors');report.passed=true;
}catch(error){report.passed=false;report.failure=error.message;process.exitCode=1}
finally{fs.writeFileSync(path.join(evidence,'RESULT.json'),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify({passed:report.passed,checked:report.pages.length,interactions:report.interactions,failure:report.failure}));ws?.close();chrome.kill('SIGTERM');server.close();await new Promise(resolve=>{chrome.once('exit',resolve);setTimeout(resolve,1500)});fs.rmSync(profile,{recursive:true,force:true})}
