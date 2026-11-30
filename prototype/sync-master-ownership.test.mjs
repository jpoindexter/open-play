import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {AudioEngine} from './engine.js';
import {createSmartSync} from './smart-sync.js';
import {createSyncMaster} from './sync-master.js';
import {cancelSimpleSync} from './sync.js';
import {currentDeckBPM} from './deck-tempo.js';

// Actual app controller/Smart Sync/engine; controlled graph, clock and live ACKs.
// This does not measure PCM, native input, musical alignment or audible pops.
test('a newer Smart master choice revokes an older held alignment without losing the new match',async t=>{
 const engine=new AudioEngine(),acks=[],adapters=[],routed=[],retired=[];
 const decks=[126,120,140,120].map((bpm,index)=>({index,track:{id:String(index),bpm,grid:0,duration:60},position:3,anchorPosition:3,anchorTime:1,rate:1,playing:true,keylock:index%2===1}));
 const state={decks,deckCount:4,focus:0,settings:{'Sync Mode':'Smart Sync'}};
 engine.ctx={currentTime:1};engine.resume=async()=>{};engine.applyChannelFX=async()=>{};
 engine.buffer=async()=>({duration:60,sampleRate:44100});
 engine.cancelDeckScratchRequest=()=>{};engine.setDeckTrackGain=()=>{};engine.disposeVoice=()=>{};
 for(const d of decks){engine.nodes[d.index]={};engine.voices.set(d.index,{sources:[{playbackRate:{value:1}}]});}
 const originals=decks.map(d=>engine.voices.get(d.index));
 engine.routeOrdinaryVoice=(d,voice)=>{routed.push(d.index);engine.voices.set(d.index,voice);};
 engine.retireVoiceAt=(index,voice)=>retired.push({index,voice});
 engine.createForwardKeylock=async options=>{
  const adapter={outputs:[],disposed:false,snapshot:()=>({groups:[{latency:.02}]}),stateAt:()=>({rate:options.rate}),async dispose(){this.disposed=true;}};
  adapter.start=async ({position,when})=>new Promise(resolve=>acks.push({signal:options.signal,release:()=>resolve({position,when,playing:true})}));
  adapters.push(adapter);return adapter;
 };
 const smartSync=createSmartSync({engine,state}),syncMaster=createSyncMaster({decks:()=>decks});
 engine.onGridTimeline=(d,options)=>smartSync.timeline(d,options);
 const source=readFileSync(new URL('./app.js',import.meta.url),'utf8');
 const scope={engine,state,smartSync,syncMaster,cancelSimpleSync,tempoSliders:{cancel(){}},persist(){}};
 vm.runInNewContext(source.slice(source.indexOf('async function deckAction('),source.indexOf('\nlet importTail=')),scope);
 const settle=p=>p.then(()=>({status:'fulfilled'}),error=>({status:'rejected',name:error.name}));
 async function until(check){for(let n=0;n<150;n++){if(check())return;await Promise.resolve();}assert.fail('Actual engine did not reach the held ACK');}
 t.after(async()=>{acks.forEach(ack=>ack.release());decks.forEach(d=>engine.pause(d));for(const adapter of adapters)await adapter.dispose();assert.equal(engine.voices.size,0);assert.equal(engine.transforms.size,0);});
 await scope.deckAction('syncMaster',0,{},{});
 const older=settle(scope.deckAction('sync',1,{},{}));await until(()=>acks[0]);
 assert.equal(engine.voices.get(1),originals[1]);assert.equal(decks[1].rate,1.05);
 smartSync.setMaster(decks[0]);assert.equal(acks[0].signal.aborted,false,'Unchanged master must preserve its pending follower');
 await scope.deckAction('syncMaster',2,{},{});
 assert.equal(acks[0].signal.aborted,true,'Explicit MASTER must cancel old owned preparation before another Sync action');
 const newer=settle(scope.deckAction('sync',3,{},{}));await until(()=>acks[1]);
 const aborted=acks[0].signal.aborted;
 acks[0].release();const oldResult=await older;
 acks[1].release();const newResult=await newer;
 assert.deepEqual(oldResult,{status:'rejected',name:'AbortError'},'Old Smart match must not commit after the newer master choice');
 assert.equal(aborted,true,'Abort old owned preparation before its held ACK routes audio');
 assert.deepEqual(newResult,{status:'fulfilled'});
 assert.equal(engine.voices.get(1),originals[1]);assert.equal(decks[1].rate,1);assert.equal(decks[1].playing,true);
 assert.equal(decks[1].sync,undefined);assert.equal(decks[1].syncRole,undefined);assert.equal(adapters[0].disposed,true);
 assert.equal(syncMaster.master(),decks[2]);assert.equal(smartSync.captureTempo(),140);assert.equal(decks[2].syncRole,'primary');
 assert.equal(engine.voices.get(2),originals[2]);assert.equal(decks[2].rate,1);
 assert.equal(engine.voices.get(0),originals[0]);assert.equal(decks[0].rate,1);
 assert.equal(decks[0].playing,true);assert.equal(currentDeckBPM(decks[0],engine,{smartSync:true,targetBPM:smartSync.captureTempo()}),126);
 assert.equal(decks[0].sync,false,'Unmatched outgoing audio must leave the new Sync group');
 assert.equal(decks[0].syncState,'relative');assert.equal(decks[0].syncRole,null);
 assert.equal(decks[3].rate,140/120);assert.equal(decks[3].syncState,'beat');assert.equal(decks[3].syncRole,'secondary');
 assert.equal(engine.voices.get(3).liveKeylock,adapters[1]);assert.equal(adapters[1].disposed,false);
 assert.deepEqual(routed,[3]);assert.deepEqual(retired,[{index:3,voice:originals[3]}]);
 assert.equal(decks.every(d=>!d.processing),true);assert.equal(engine.transforms.size,0);
 smartSync.setMaster(decks[3]);
 assert.equal(decks[2].sync,true);assert.equal(decks[2].syncState,'beat');assert.equal(decks[2].syncRole,'secondary');
 assert.equal(decks[3].sync,true);assert.equal(decks[3].syncRole,'primary');assert.equal(smartSync.captureTempo(),140);
});
