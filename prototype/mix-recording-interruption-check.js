const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const assert=(value,message)=>{if(!value)throw Error(message);};
async function until(check,label){
 const end=performance.now()+4000;
 while(!check()){assert(performance.now()<end,label+' timed out');await sleep(10);}
}
// Real native stop event outside the user Stop path, in a disposable muted session.
// This does not induce a genuine codec error or prove partial-file audio quality.
export async function runMixRecordingInterruptionCheck({state,engine}){
 const report={completed:false,scope:'Actual recording buttons, native codec and externally initiated recorder.stop; source regression separately controls error ordering. No encoder fault, listening, hardware or saved-file acceptance.'};
 let admitted=false,controls=[],previews=[];
 const click=selector=>{const node=document.querySelector(selector);assert(node,'Missing '+selector);node.click();};
 try{
  assert(state.tracks.every(track=>track.demo),'Use a disposable generated-only session');
  assert(state.decks.every(d=>!d.playing&&!d.processing&&!d.playQueued),'Stop all decks');
  assert(!engine.recording&&!state.recordBlob,'Use a fresh session without an existing capture');admitted=true;
  engine.init();engine.audioMonitor.mutePhysical(true);await engine.resume();
  await until(()=>!state.analysis,'Startup analysis');
  await until(()=>document.querySelector('.library-wave-preview img'),'Library preview');
  click('[data-panel="recording"]');
  controls=[...document.querySelectorAll('.deck button,.channel-strip input,#crossfader')];
  previews=[...document.querySelectorAll('.library-wave-preview img')];
  click('#record-toggle');await until(()=>engine.recording,'Recording start');
  const interrupted=engine.recorder;await sleep(300);
  // No engine.recordStop/user Stop: exercise the previously unhandled native event.
  interrupted.stop();
  await until(()=>!engine.recording&&state.recordBlob?.size>0,'Unsolicited final data and UI recovery');
  const first=state.recordBlob;
  assert(document.querySelector('#record-toggle').textContent.includes('Start'),'Stop button stayed active');
  assert(!document.querySelector('#record-download').disabled,'Final capture unavailable');
  report.firstCapture={bytes:first.size,type:first.type};
  click('#record-toggle');await until(()=>engine.recording&&engine.recorder!==interrupted,'Fresh recording');
  await sleep(300);click('#record-toggle');
  await until(()=>!engine.recording&&state.recordBlob!==first,'Fresh capture finalization');
  assert(state.recordBlob.size>0&&first.size===report.firstCapture.bytes,'Capture was lost');
  report.nextCapture={bytes:state.recordBlob.size,type:state.recordBlob.type};
  report.controls={observed:controls.length,retained:controls.filter(node=>node.isConnected).length};
  report.previews={observed:previews.length,retained:previews.filter(node=>node.isConnected).length};
  assert(controls.length>0&&report.controls.retained===controls.length,'Core controls replaced');
  assert(previews.length>0&&report.previews.retained===previews.length,'Library previews replaced');
  report.completed=true;
 }catch(error){report.error={name:error.name,message:error.message};}
 finally{
  if(admitted){
   if(engine.recording)await engine.recordStop().catch(error=>{report.cleanupError=error.message;});
   engine.audioMonitor?.mutePhysical(true);
  }
  report.allStopped=state.decks.every(d=>!d.playing&&!d.processing&&!d.playQueued);
  report.physicalMuted=!!engine.audioMonitor?.snapshot().physicalMuted;
  report.completed=report.completed&&report.allStopped&&report.physicalMuted&&!engine.recording;
 }
 return report;
}
