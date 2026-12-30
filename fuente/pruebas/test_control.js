// Prueba del control del Traspaso de Mando contra un OBS simulado.
const {chromium}=require('playwright');const mock=require('./mock_obs.js');
const K='file:///home/claude/traspaso-rectoria-ucsh-obs/CONTROL_EN_VIVO.html';
const wait=ms=>new Promise(r=>setTimeout(r,ms));let fails=0;const ok=(c,m)=>{console.log((c?'  ok  ':'  FALLA ')+m);if(!c)fails++};
(async()=>{const st=mock((st,{scene,addItem})=>{scene('ESTUDIO');st.inputs['Camara 1']={kind:'dshow_input',set:{}};addItem('ESTUDIO','Camara 1')});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:950}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(K);await p.evaluate(()=>localStorage.clear());await p.goto(K);await wait(500);
 await p.fill('#host','localhost');await p.fill('#port','4455');await p.click('#bconn');await wait(1200);
 await p.click('#binstall');for(let i=0;i<80;i++){await wait(250);if(await p.evaluate(()=>!document.getElementById('binstall').disabled))break}
 const sc=Object.keys(st.scenes);console.log('   escenas:',sc.join(', '));
 for(const s of ['INICIO','ESTUDIO','MOMENTO','PROGRAMA','TRASPASO','PAUSA','REPLAY','FINAL','PIP_PRESENTACION'])ok(sc.includes(s),'escena '+s);
 ok(!sc.includes('CARRERA')&&!sc.includes('NOMINA'),'sin escenas de la titulación');
 const ins=Object.keys(st.inputs);ok(ins.includes('RECT Traspaso')&&ins.includes('RECT Programa')&&ins.includes('RECT Momento en pantalla'),'fuentes RECT instaladas');
 const paths=ins.map(n=>(st.inputs[n].set||{}).local_file||(st.inputs[n].set||{}).url||'').filter(Boolean);ok(paths.length&&paths.every(x=>!/UCSH_/.test(x)),'rutas a Paneles/RECT_*.html: '+paths.find(x=>/Traspaso/.test(x)));
 const n=await p.evaluate(()=>S.ag.length);ok(n===10,'programa de ejemplo con 10 momentos');
 await p.click('#bnext');await wait(500);ok(await p.evaluate(()=>S.cur===1),'siguiente pasa al momento 2');
 await p.click('#bnext');await wait(1800);const last=st.vendor.filter(v=>v.event_data).pop().event_data;
 ok(last.lt&&last.lt.nombre==='Nombre Apellido'&&last.lt.cargo==='Capellán','lower third automático de quien interviene: '+JSON.stringify(last.lt));
 await p.fill('#tr_s_nom','Nombre Saliente');await p.fill('#tr_e_nom','Nombre Entrante');await wait(600);
 const ev=st.vendor.filter(v=>v.event_data).pop().event_data;ok(ev.tr&&ev.tr.s_nom==='Nombre Saliente'&&ev.tr.e_nom==='Nombre Entrante'&&ev.tr.e_per==='Período 2027–2030','datos del traspaso llegan a OBS');
 await p.click('#tr_go');await wait(800);ok(st.prog==='TRASPASO','botón pone TRASPASO al aire');
 await p.evaluate(()=>document.getElementById('paste').closest('details').open=true);
 await p.fill('#paste','Ingreso de autoridades\nHimno Nacional\nDiscurso del Rector entrante | Nombre Apellido | Rector UCSH 2027–2030');await p.click('#bpaste');await wait(400);
 const ag=await p.evaluate(()=>S.ag);ok(ag.length===3&&ag[1].t==='Himno Nacional'&&!ag[1].o&&ag[2].c==='Rector UCSH 2027–2030','pegar programa: '+JSON.stringify(ag));
 ok(await p.evaluate(()=>!!localStorage.getItem('rect-ctl')&&!localStorage.getItem('ucsh-ctl')),'guarda en su propio espacio (no pisa el kit de titulación)');
 await p.screenshot({path:'/tmp/rect_control.png'});
 ok(errs.length===0,'sin errores de página '+errs.join(' | '));await b.close();st.close();
 console.log(fails?'FALLAS: '+fails:'TODO OK');process.exit(fails?1:0)})();
