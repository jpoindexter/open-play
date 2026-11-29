import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {AudioEngine} from './engine.js';
import {createInstantDouble} from './instant-double.js';
test('source Load during pending Instant Double ACK cannot commit cancelled incoming voice',async t=>{
const app=readFileSync(new URL('./app.js',import.meta.url),'utf8');
const deferred=()=>{let resolve;const promise=new Promise(r=>resolve=r);return{promise,resolve};};
const ready=deferred(),held=deferred(),engine=new AudioEngine(),events=[];
const old={id:'old-source',title:'Old source',bpm:120,grid:0,duration:30,cues:[],analyzed:true},replacement={...old,id:'new-source',title:'New source'};
const decks=Array.from({length:2},(_,index)=>({index,track:old,position:3,anchorPosition:3,anchorTime:1,rate:1,keylock:true,keyShift:0,loop:false,reverse:false,repeat:false,stemSlip:'off',playing:index===0,sync:false}));
const [a,b]=decks,state={decks,selected:old.id,settings:{'Instant Doubles':false,'Lock Playing Deck':false,'Use Auto Gain':false,'Analyze Stems':false},fx:[[],[]],fxRoutes:[],flip:{deck:-1},focus:0};
engine.ctx={currentTime:1};engine.nodes=[{},{}];engine.resume=async()=>{};engine.buffer=async()=>({duration:30,sampleRate:44100});engine.applyChannelFX=async()=>{};engine.configureFX=()=>{};engine.setDeckTrackGain=()=>{};engine.cancelDeckScratchRequest=()=>{};
engine.voices.set(0,{sources:[]});
const adapters=[];
engine.createForwardKeylock=async options=>{const adapter={outputs:[],disposed:false,snapshot:()=>({groups:[{latency:.02}]}),stateAt:()=>({rate:options.rate,playing:true}),position:()=>3,
 async start(settings){events.push('incoming backend start issued; ACK held');ready.resolve();await held.promise;events.push('held backend ACK delivered');return{...settings,playing:true};},
 async dispose(){this.disposed=true;events.push('adapter disposed');}};adapters.push(adapter);return adapter;};
engine.routeOrdinaryVoice=(d,v)=>{events.push('voice committed deck '+d.index);engine.voices.set(d.index,v);};engine.retireVoiceAt=()=>{};engine.disposeVoice=(_i,v)=>v.liveKeylock?.dispose();
const noop=()=>{},cancel={cancelDeck:noop};let instantDouble;
const scope={state,engine,trackById:id=>[old,replacement].find(t=>t.id===id),smartSync:{loaded:noop,manipulated:noop},tempoSliders:{cancel:noop},
 autoplayRequests:new WeakMap(),playRequests:new WeakMap(),deckLoadRequests:new WeakMap(),faderStarts:new Map(),
 get instantDouble(){return instantDouble;},cueHolds:cancel,deckScratchControls:cancel,pitchPlay:cancel,loopPads:cancel,manualLoops:cancel,slicer:cancel,stemSlipControls:cancel,
 trackGain:{refresh:noop},notify:m=>events.push('notice '+m),renderDecks:noop,renderTracks:noop,drawWaves:noop};
vm.runInNewContext(app.match(/^function cancelPendingPlay.*$/m)[0]+'\n'+app.slice(app.indexOf('async function load(index,'),app.indexOf('\nconst deckKeyShift='))+'\nglobalThis.actualLoad=load;',scope);
instantDouble=createInstantDouble({state,engine,load:(...args)=>scope.actualLoad(...args)});
const report={baseline:'e07b2ef',case:'Source Load after incoming Instant Double backend scheduling, before ACK',scope:'Actual AudioEngine, createInstantDouble and extracted installed app.Load. Controlled graph/clock/backend ACK; no native/UI/PCM/listening/hardware claim.'};
let pending;
try{
 pending=instantDouble(1,a);await ready.promise;report.beforeSourceLoad={sourceTrack:a.track.id,incomingTrack:b.track.id,incomingToken:engine.startTokens.get(1),processing:b.processing,playing:b.playing,pending:instantDouble.pending(b)};
 assert.equal(report.beforeSourceLoad.processing,true);assert.equal(engine.voices.has(1),false);
 await scope.actualLoad(0,replacement.id,{skipDouble:true});events.push('actual app.Load source replacement completed');
 report.afterSourceLoad={sourceTrack:a.track.id,sourcePlaying:a.playing,incomingToken:engine.startTokens.get(1),incomingTrack:b.track.id,incomingPlaying:b.playing,hasIncomingVoice:engine.voices.has(1),pending:instantDouble.pending(b),sourceToken:engine.startTokens.get(0),sourceRate:a.rate,sourcePosition:a.position};
 assert.equal(a.track,replacement);assert.equal(a.playing,false);assert.equal(engine.voices.has(1),false);
 held.resolve();const result=await pending;
 report.afterAck={doubleResult:result,sourceTrack:a.track.id,incomingTrack:b.track.id,incomingToken:engine.startTokens.get(1),playing:b.playing,processing:b.processing,incomingVoice:engine.voices.has(1),adapterDisposed:adapters.every(x=>x.disposed),pending:instantDouble.pending(b),sourceTrackAfterAck:a.track.id,sourceTokenAfterAck:engine.startTokens.get(0),sourceRateAfterAck:a.rate,sourcePositionAfterAck:a.position,sourceVoiceAfterAck:engine.voices.has(0)};
 assert.equal(a.track,replacement);assert.equal(engine.startTokens.get(0),report.afterSourceLoad.sourceToken);assert.equal(a.rate,report.afterSourceLoad.sourceRate);assert.equal(a.position,report.afterSourceLoad.sourcePosition);assert.equal(engine.voices.has(0),false);assert.equal(engine.startTokens.get(1),report.afterSourceLoad.incomingToken);
 report.observedFailure=result===false&&b.playing&&engine.voices.has(1);report.events=events;
}finally{held.resolve();await Promise.allSettled([pending]);for(const d of decks)engine.pause(d);for(const a of adapters)await a.dispose();report.cleanup={playing:decks.some(d=>d.playing||d.processing),voices:engine.voices.size,transforms:engine.transforms.size,adaptersDisposed:adapters.every(x=>x.disposed)};t.diagnostic(JSON.stringify(report));}
assert.equal(report.afterAck.doubleResult,false,'Superseded Double must report cancellation');
assert.equal(report.afterAck.playing,false,'Cancelled Instant Double returned false but committed stale incoming voice after source Load');
assert.equal(report.afterAck.incomingVoice,false,'Cancelled incoming voice retained');
assert.equal(report.afterAck.adapterDisposed,true,'Cancelled backend not disposed');
assert.equal(report.afterAck.pending,false);
assert.deepEqual(report.cleanup,{playing:false,voices:0,transforms:0,adaptersDisposed:true});

});
