// OBS WebSocket v5 simulado para probar CONTROL_EN_VIVO de FCC 3 (escenas, fuentes, reproductores, búfer de repetición).
const {WebSocketServer}=require('ws');
module.exports=function(seed){
 const st={scenes:{},inputs:{},nid:1,prog:'ESTUDIO',prev:'',log:[],video:{baseWidth:1920,baseHeight:1080},rb:{active:false},media:{},muted:{},vendor:[]};
 function scene(n){if(!st.scenes[n])st.scenes[n]=[];return st.scenes[n]}
 function addItem(sc,src,en){const it={sceneItemId:st.nid++,sourceName:src,sceneItemEnabled:en!==false,transform:{}};scene(sc).push(it);return it}
 if(seed)seed(st,{scene,addItem});
 const wss=new WebSocketServer({port:4455});let sock=null;
 function ev(t,d){if(sock)sock.send(JSON.stringify({op:5,d:{eventType:t,eventData:d||{}}}))}
 function mstat(n){const m=st.media[n]||(st.media[n]={dur:12000,cur:0,state:'OBS_MEDIA_STATE_PAUSED',t:Date.now(),spd:100});
  if(m.state==='OBS_MEDIA_STATE_PLAYING'){m.cur+= (Date.now()-m.t)*m.spd/100;m.t=Date.now();if(m.cur>=m.dur){m.cur=m.dur;m.state='OBS_MEDIA_STATE_ENDED';setTimeout(()=>ev('MediaInputPlaybackEnded',{inputName:n}),10)}}
  return m}
 const H={
  GetVersion:()=>({obsVersion:'31.0.0',obsWebSocketVersion:'5.5.0'}),
  GetSceneList:()=>({scenes:Object.keys(st.scenes).map((n,i)=>({sceneName:n,sceneIndex:i})),currentProgramSceneName:st.prog,currentPreviewSceneName:st.prev}),
  CreateScene:d=>{scene(d.sceneName)},
  GetInputList:()=>({inputs:Object.entries(st.inputs).map(([n,v])=>({inputName:n,inputKind:v.kind}))}),
  GetInputSettings:d=>({inputSettings:(st.inputs[d.inputName]||{}).set||{}}),
  CreateInput:d=>{if(st.inputs[d.inputName])return {fail:'exists'};st.inputs[d.inputName]={kind:d.inputKind,set:d.inputSettings||{}};const it=addItem(d.sceneName,d.inputName,d.sceneItemEnabled);return {sceneItemId:it.sceneItemId}},
  SetInputSettings:d=>{const i=st.inputs[d.inputName];if(!i)return {fail:'no input'};i.set=Object.assign(d.overlay===false?{}:i.set,d.inputSettings)},
  SetInputName:d=>{const i=st.inputs[d.inputName];if(!i||st.inputs[d.newInputName])return {fail:'rename'};st.inputs[d.newInputName]=i;delete st.inputs[d.inputName];for(const s in st.scenes)st.scenes[s].forEach(x=>{if(x.sourceName===d.inputName)x.sourceName=d.newInputName})},
  CreateSceneItem:d=>{if(!st.scenes[d.sourceName]&&!st.inputs[d.sourceName])return {fail:'no source '+d.sourceName};const it=addItem(d.sceneName,d.sourceName,d.sceneItemEnabled);return {sceneItemId:it.sceneItemId}},
  RemoveSceneItem:d=>{st.scenes[d.sceneName]=scene(d.sceneName).filter(x=>x.sceneItemId!==d.sceneItemId)},
  GetSceneItemList:d=>({sceneItems:scene(d.sceneName).map((x,i)=>({sceneItemId:x.sceneItemId,sourceName:x.sourceName,sceneItemEnabled:x.sceneItemEnabled,sceneItemIndex:i}))}),
  GetSceneItemId:d=>{const it=scene(d.sceneName).find(x=>x.sourceName===d.sourceName);return it?{sceneItemId:it.sceneItemId}:{fail:'no item'}},
  SetSceneItemIndex:d=>{const a=scene(d.sceneName),i=a.findIndex(x=>x.sceneItemId===d.sceneItemId);if(i<0)return {fail:'no item'};const [it]=a.splice(i,1);a.splice(Math.min(d.sceneItemIndex,a.length),0,it)},
  SetSceneItemEnabled:d=>{const it=scene(d.sceneName).find(x=>x.sceneItemId===d.sceneItemId);if(!it)return {fail:'no item'};it.sceneItemEnabled=d.sceneItemEnabled;st.log.push(['enabled',d.sceneName,it.sourceName,d.sceneItemEnabled,Date.now()])},
  SetSceneItemTransform:d=>{const it=scene(d.sceneName).find(x=>x.sceneItemId===d.sceneItemId);if(!it)return {fail:'no item'};Object.assign(it.transform,d.sceneItemTransform)},
  GetVideoSettings:()=>Object.assign({fpsNumerator:30,fpsDenominator:1,outputWidth:1920,outputHeight:1080},st.video),
  GetReplayBufferStatus:()=>({outputActive:st.rb.active}),StartReplayBuffer:()=>{st.rb.active=true;ev('ReplayBufferStateChanged',{outputActive:true})},StopReplayBuffer:()=>{st.rb.active=false},
  GetProfileParameter:d=>({parameterValue:d.parameterName==='Mode'?'Simple':(st['pp_'+d.parameterName]||null)}),SetProfileParameter:d=>{st['pp_'+d.parameterName]=d.parameterValue},
  SaveReplayBuffer:()=>{const p='C:/Videos/Replay '+(st.nid++)+'.mkv';st.last=p;setTimeout(()=>ev('ReplayBufferSaved',{savedReplayPath:p}),150)},GetLastReplayBufferReplay:()=>({savedReplayPath:st.last}),
  GetMediaInputStatus:d=>{const m=mstat(d.inputName);return {mediaState:m.state,mediaDuration:m.dur,mediaCursor:Math.round(m.cur)}},
  TriggerMediaInputAction:d=>{const m=mstat(d.inputName),a=d.mediaAction;if(/RESTART/.test(a)){m.cur=0;m.state='OBS_MEDIA_STATE_PLAYING';m.t=Date.now()}else if(/PLAY$/.test(a)){if(m.state!=='OBS_MEDIA_STATE_ENDED'){m.state='OBS_MEDIA_STATE_PLAYING';m.t=Date.now()}}else if(/PAUSE/.test(a)){m.state='OBS_MEDIA_STATE_PAUSED'}else if(/STOP/.test(a))m.state='OBS_MEDIA_STATE_STOPPED'},
  SetMediaInputCursor:d=>{const m=mstat(d.inputName);m.cur=d.mediaCursor;if(m.state==='OBS_MEDIA_STATE_ENDED')m.state='OBS_MEDIA_STATE_PAUSED'},
  SetInputMute:d=>{st.muted[d.inputName]=d.inputMuted},
  GetSourceScreenshot:()=>({imageData:'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg=='}),
  GetCurrentProgramScene:()=>({currentProgramSceneName:st.prog,sceneName:st.prog}),SetCurrentProgramScene:d=>{st.prog=d.sceneName;st.log.push(['program',d.sceneName,Date.now()]);ev('CurrentProgramSceneChanged',{sceneName:d.sceneName})},
  GetCurrentPreviewScene:()=>({currentPreviewSceneName:st.prev}),SetCurrentPreviewScene:d=>{st.prev=d.sceneName},
  GetStudioModeEnabled:()=>({studioModeEnabled:false}),TriggerStudioModeTransition:()=>{},
  CallVendorRequest:d=>{st.vendor.push(d.requestData);return {responseData:{}}},
  GetSceneTransitionList:()=>({currentSceneTransitionName:'Fundido',transitions:[{transitionName:'Fundido',transitionKind:'fade_transition'}]}),
  PressInputPropertiesButton:()=>{},GetInputVolume:()=>({inputVolumeMul:1})};
 wss.on('connection',ws=>{sock=ws;ws.send(JSON.stringify({op:0,d:{obsWebSocketVersion:'5.5.0',rpcVersion:1}}));
  ws.on('message',raw=>{const m=JSON.parse(raw);if(m.op===1){ws.send(JSON.stringify({op:2,d:{negotiatedRpcVersion:1}}));return}
   if(m.op===6){const f=H[m.d.requestType];let r=f?f(m.d.requestData||{}):undefined;const ok=!(r&&r.fail);if(!f)st.log.push(['unknown',m.d.requestType]);
    ws.send(JSON.stringify({op:7,d:{requestType:m.d.requestType,requestId:m.d.requestId,requestStatus:{result:ok,code:ok?100:600,comment:ok?'':r.fail},responseData:ok?(r&&r.responseData?r.responseData:r)||{}:{}}}))}})});
 st.close=()=>wss.close();return st};
