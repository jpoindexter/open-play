// One capture owns its data and final stop event, including browser interruptions.
export function createMixRecording(engine){
 let starting=null,session=null;
 function start(){
  if(starting)return starting;
  if(session?.recorder.state==='inactive'||session?.stopping)return Promise.reject(new Error('Wait for the current capture to finish before starting another.'));
  if(engine.recording)return Promise.resolve();
  starting=(async()=>{
   await engine.resume();
   const Recorder=window.MediaRecorder;
   if(!Recorder)throw new Error('This browser does not support mix recording.');
   const chunks=[],type=['audio/webm;codecs=opus','audio/webm','audio/mp4'].find(t=>Recorder.isTypeSupported(t));
   const recorder=new Recorder(engine.destination.stream,type?{mimeType:type}:{});
   let resolve;
   const current={recorder,chunks,error:null,stopping:false,done:new Promise(done=>{resolve=done;})};
   recorder.ondataavailable=event=>{if(event.data.size)chunks.push(event.data);};
   recorder.onerror=event=>{current.error=event.error||new Error('Mix recording was interrupted.');};
   recorder.onstop=()=>{
    if(session!==current)return;
    let blob=null;
    try{blob=new Blob(chunks,{type:recorder.mimeType});}catch(error){current.error=error;}
    engine.recordingResult={blob,error:current.error};engine.recording=false;session=null;
    recorder.ondataavailable=recorder.onerror=recorder.onstop=null;
    resolve(blob);
   };
   recorder.start(250);
   session=current;engine.recorder=recorder;engine.chunks=chunks;engine.recording=true;engine.recordStarted=engine.ctx.currentTime;
  })();
  const pending=starting,clear=()=>{starting=null;};
  void pending.then(clear,clear);return pending;
 }
 function stop(){
  if(starting)return starting.then(stop);
  if(!session)return Promise.resolve(null);
  if(session.stopping||session.recorder.state==='inactive')return session.done;
  const current=session;current.stopping=true;
  try{current.recorder.stop();}catch(error){current.stopping=false;return Promise.reject(error);}
  return current.done;
 }
 return{start,stop};
}
