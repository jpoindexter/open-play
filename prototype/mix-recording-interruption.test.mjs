import test from 'node:test';
import assert from 'node:assert/strict';
import {AudioEngine} from './engine.js';
import {createMixRecordingFeedback} from './mix-recording-feedback.js';

test('unexpected recorder failure retains final data and permits a fresh capture',async t=>{
 const oldWindow=globalThis.window,instances=[];
 class Recorder{
  static isTypeSupported(){return true;}
  constructor(){this.mimeType='audio/webm';this.state='inactive';this.stopCalls=0;instances.push(this);}
  start(){this.state='recording';}
  stop(){assert.notEqual(this.state,'inactive');this.stopCalls++;this.state='inactive';}
  data(text){this.ondataavailable?.({data:new Blob([text])});}
  finish(){this.onstop?.();}
 }
 globalThis.window={MediaRecorder:Recorder};
 t.after(()=>{if(oldWindow===undefined)delete globalThis.window;else globalThis.window=oldWindow;});
 const engine=new AudioEngine();engine.ctx={currentTime:12};engine.destination={stream:{}};engine.resume=async()=>{};
 const state={},notices=[],toggle={textContent:'■ Stop recording',classList:{toggle(){}}},output={textContent:''},download={disabled:true};
 const nodes={'#record-toggle':toggle,'#record-result':output,'#record-download':download};
 const feedback=createMixRecordingFeedback({state,engine,$:key=>nodes[key],notify:text=>notices.push(text)});
 await engine.recordStart();const failed=instances[0];failed.data('saved prefix');
 failed.state='inactive';failed.onerror?.({error:new DOMException('Encoder stopped','UnknownError')});
 // The browser sends final data and stop after its error, without a user Stop click.
 failed.data(' + final tail');failed.finish();
 assert.equal(engine.recording,false,'Unexpected native stop leaves the app falsely recording');
 assert.equal(await engine.recordingResult.blob.text(),'saved prefix + final tail');
 assert.match(engine.recordingResult.error.message,/Encoder stopped/);
 feedback();
 assert.equal(state.recordBlob,engine.recordingResult.blob);assert.equal(download.disabled,false);
 assert.equal(toggle.textContent,'● Start recording');assert.match(output.textContent,/interrupted.*Download available/);
 feedback();assert.equal(notices.length,1,'Report one interruption, not one notification per frame');
 const recovered=engine.recordingResult.blob;
 await engine.recordStart();assert.equal(instances.length,2);const next=instances[1];
 // Recorder may be inactive before the queued final data/stop events reach us.
 next.state='inactive';const stopped=engine.recordStop();
 await assert.rejects(engine.recordStart(),/finish/i);
 assert.equal(next.stopCalls,0,'Do not call native stop on an already inactive recorder');
 next.data('new capture');next.finish();assert.equal(await (await stopped).text(),'new capture');
 assert.equal(engine.recording,false);assert.equal(engine.recordingResult.error,null);feedback();
 assert.equal(await state.recordBlob.text(),'new capture');assert.doesNotMatch(output.textContent,/interrupted/);
 assert.equal(await recovered.text(),'saved prefix + final tail');
 assert.equal(await engine.recordStop(),null);
});
