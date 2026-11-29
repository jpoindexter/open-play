// Refresh recording feedback in place; never replace live deck or mixer controls.
export function createMixRecordingFeedback({state,engine,$,notify}){
 let observed=null;
 return function sync(){
  const result=engine.recordingResult;
  if(result&&result!==observed){
   observed=result;
   if(result.blob?.size)state.recordBlob=result.blob;
   if(result.error)notify('Recording interrupted: '+result.error.message+(result.blob?.size?' Captured data is available to download.':state.recordBlob?' Previous capture retained.':' No captured data is available.'));
  }
  const toggle=$('#record-toggle');
  if(toggle){
   const active=!!engine.recording,label=active?'■ Stop recording':'● Start recording';
   if(toggle.textContent!==label)toggle.textContent=label;
   toggle.classList.toggle('active',active);
  }
  const download=$('#record-download');if(download)download.disabled=!state.recordBlob;
  const output=$('#record-result');
  if(output&&(state.recordBlob||result?.error)){
   const text=(result?.error?'Recording interrupted. ':'')+(state.recordBlob?'Last capture: '+state.recordBlob.size+' bytes. Download available.':'No captured data is available.');
   if(output.textContent!==text)output.textContent=text;
  }
 };
}
