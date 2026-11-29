import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {validateBackup,trackMetadata} from './library-state.js';
import {createSessionStorage,sessionKey} from './session-storage.js';
import {snapshotDeckSession} from './deck-session.js';
import {newDeck} from './fixtures.js';

const app=readFileSync(new URL('./app.js',import.meta.url),'utf8');
const panels=readFileSync(new URL('./panels.js',import.meta.url),'utf8');
const section=(source,start,end)=>{
 const begin=source.indexOf(start),finish=source.indexOf(end,begin);
 assert(begin>=0&&finish>begin);return source.slice(begin,finish);
};
const plain=value=>JSON.parse(JSON.stringify(value));
const deferred=()=>{let resolve;const promise=new Promise(done=>resolve=done);return{promise,resolve};};

// Real queue, restore handler and persistence; only measurement/UI/audio endpoints are controlled.
test('library restore waits for analysis before reading or committing, then explicit retry saves the exact backup',async()=>{
 const hash='a'.repeat(64),track={id:'local-'+hash,contentHash:hash,title:'Owned fixture',duration:30,
  bpm:120,key:'Am',grid:0,gridMarkers:[],gridWarpMarkers:[],cues:[],savedLoops:[],metadataRevision:0,metadataSources:{}};
 const records=new Map();let saves=0,reads=0;
 const owner=createSessionStorage({getItem:key=>records.get(key)??null,setItem:(key,value)=>{saves++;records.set(key,value);}});owner.load();
 const state={tracks:[track],localTags:{},crates:[],settings:{},decks:Array.from({length:4},(_,i)=>newDeck(i)),deckCount:2,
  selected:track.id,samples:[],analysisSettings:{analyzeKey:true,analyzeTempo:true},video:{},fxTempo:[],fxBeatMultipliers:[1,1],mappings:[],prepare:[],history:[],historySessions:[],analysis:false};
 const nodes={'#modal':{open:true},'#restore-library':{isConnected:true}},measurement=deferred(),started=deferred(),reading=deferred();
 const result={bpm:128,key:'Cm',duration:30,analyzedDuration:30,gain:{recommendedDb:-1},warnings:[],grid:{firstBeat:.2,beats:[.2,.66875]},tempo:{confidence:.9}};
 const context=vm.createContext({state,s:state,validateBackup,trackMetadata,snapshotDeckSession,sessionStorage:owner,
  analysisQueue:[],analysisController:null,analysisJob:null,AbortController,DOMException,
  engine:{position:d=>d.position,buffer:async()=>({}),setMonitorSettings(){},setMixerSettings(){}},
  analyzeBuffer:async()=>{started.resolve();return measurement.promise;},trackGain:{measurementReady(){}},
  a:{trackGain:{refresh(){}},setMasterOutput(){},setMasterVolume(){}},
  trackById:id=>state.tracks.find(t=>t.id===id),$:id=>nodes[id]??={},percent:(_name,fallback)=>fallback,
  snapshotVideoState:x=>x,normalizeFXTempoSettings:x=>x,updateSessionStatus(){},monitorState(){},mixerSettingsFromPreferences(){},refreshChannelFilters(){},applyEQBoost(){},
  renderCrates(){},renderTracks(){},renderDecks(){},drawWaves(){},smartSync:{reconcile(){}},refreshAnalysisControls(){},updateAnalysisStatus(){},notify(){}});
 vm.runInContext(section(app,'function sessionSnapshot(){','function dialog(').replace('export function persist','function persist'),context);
 vm.runInContext(section(app,'function cancelAnalysis(','function analyze('),context);
 vm.runInContext(section(panels,'const restoreInput = $("#restore-library");','$("#find-duplicates").onclick'),context);
 const metadata={bpm:120,key:'Am',grid:0,gridWarpMarkers:[{time:10,bpm:130}],metadataRevision:0};
 const backup={format:'open-play-prototype-1',crates:[],settings:{},tags:[{id:track.id,...metadata}]};
 const choose=text=>{nodes['#restore-library'].value='backup.json';return nodes['#restore-library'].onchange({target:{files:[{text:()=>{reads++;return text();}}]}});};
 context.persist();const before={metadata:plain(trackMetadata(track)),saved:records.get(sessionKey),saves};
 const awaitingRead=choose(()=>reading.promise);
 const analysis=context.enqueueAnalysis([track],{replaceTempo:true,replaceKey:true});await started.promise;
 try{
  assert.equal(state.analysis,true);reading.resolve(JSON.stringify(backup));await awaitingRead;
  assert.match(nodes['#library-tool-result'].textContent,/analysis.*finish|cancel/i,'Analysis starting during file read must reject restore');
  assert.equal(nodes['#restore-library'].value,'','Rejected selection must allow choosing the same backup on retry');
  assert.deepEqual(plain(trackMetadata(track)),before.metadata);assert.equal(records.get(sessionKey),before.saved);assert.equal(saves,before.saves);
  await choose(async()=>JSON.stringify(backup));
  assert.equal(reads,1,'Already-active analysis must reject before reading the selected backup');
  assert.deepEqual(plain(trackMetadata(track)),before.metadata);assert.equal(saves,before.saves);assert.equal(state.analysis,true,'Restore must not cancel user analysis');
  measurement.resolve(result);await analysis;assert.equal(state.analysis,false);assert.equal(track.bpm,128);
  await choose(async()=>JSON.stringify(backup));
  assert.equal(reads,2);assert.match(nodes['#library-tool-result'].textContent,/restored and saved/);
  const saved=JSON.parse(records.get(sessionKey)).localTags[hash];
  for(const [key,value]of Object.entries(metadata)){
   assert.deepEqual(plain(track[key]),value,`Restored ${key} must match the backup`);
   assert.deepEqual(saved[key],value,`Persisted ${key} must match the backup`);
  }
 }finally{reading.resolve(JSON.stringify(backup));measurement.resolve(result);await awaitingRead;await analysis;}
});
