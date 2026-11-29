import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import {readFileSync} from 'node:fs';
import {AudioEngine} from './engine.js';
import {createSmartSync} from './smart-sync.js';
import {createFaderStart} from './fader-start.js';
import {createDeckMIDIRouter} from './deck-midi.js';
import {createMIDI} from './midi.js';

function fixture(t){
 const previousNavigator=Object.getOwnPropertyDescriptor(globalThis,'navigator');
 t.after(()=>{if(previousNavigator)Object.defineProperty(globalThis,'navigator',previousNavigator);else delete globalThis.navigator;});
const engine=new AudioEngine(),owners=new Map(),events=[],adapters=[];
const leader={index:0,track:{id:'A',bpm:126,grid:0,duration:30},position:3,anchorPosition:3,anchorTime:1,rate:1,playing:true};
const deck={...leader,index:1,track:{id:'B',bpm:120,grid:0,duration:30},cue:0,playing:false,keylock:true,level:0};
const state={decks:[leader,deck],settings:{'Sync Mode':'Smart Sync'}};
engine.ctx={currentTime:1};engine.nodes[0]={};engine.nodes[1]={};
engine.resume=async()=>{};engine.buffer=async()=>({duration:30,sampleRate:44100,length:1323000});
engine.cancelDeckScratchRequest=()=>{};engine.setDeckTrackGain=()=>{};engine.mix=()=>{};
engine.routeOrdinaryVoice=(d,v)=>{events.push('voice committed');engine.voices.set(d.index,v);};
engine.retireVoiceAt=()=>{};engine.disposeVoice=(i,v)=>v.liveKeylock?.dispose();
engine.voices.set(0,{sources:[{playbackRate:{value:1}}]});
let releasePress,pressEntered,releaseAck,ackEntered,first=true;
const pressReady=new Promise(r=>pressEntered=r),pressHeld=new Promise(r=>releasePress=r);
const ackReady=new Promise(r=>ackEntered=r);
engine.applyChannelFX=async()=>{if(first){first=false;pressEntered();await pressHeld;}};
engine.createForwardKeylock=async options=>{
 const adapter={outputs:[],disposed:false,snapshot:()=>({groups:[{latency:.02}]}),stateAt:()=>({rate:options.rate}),position:()=>0,
 async dispose(){this.disposed=true;},
 async start(settings){events.push('adapter start awaiting acknowledgement');ackEntered();return new Promise(resolve=>{releaseAck=()=>resolve({...settings,playing:true});});}};
 adapters.push(adapter);return adapter;
};
const smart=createSmartSync({engine,state});smart.setMaster(leader);
const app=readFileSync(new URL('./app.js',import.meta.url),'utf8');
vm.runInNewContext(app.slice(app.indexOf('engine.onManualPosition ='),app.indexOf('\nengine.onGridTimeline =')),{engine,state,instantDouble:{manipulated(){}},smartSync:smart,cancelSimpleSync(){}});
const fader=createFaderStart({engine,state,smartSync:smart,owners,cancel(){},record(){},refresh(){}});
const deckMIDI=createDeckMIDIRouter({engine,state,actions:{faderStart:fader.start,resetFaderStartInput:fader.resetInput},onStatus:message=>events.push(message)});
const input={id:'controlled-device',name:'Controlled input',state:'connected'},access={inputs:new Map([[input.id,input]]),onstatechange:null};
Object.defineProperty(globalThis,'navigator',{configurable:true,value:{requestMIDIAccess:async()=>access}});
const dispatches=[];
const panels=readFileSync(new URL('./panels.js',import.meta.url),'utf8');
const noop=()=>{},context={createMIDI,receiveMIDI:message=>{const p=deckMIDI.dispatch(message,{target:'Deck 2 fader start',encoding:'7-bit absolute'});dispatches.push(p);return p;},notify:message=>events.push(message),midiSourceIds:new Set(),videoMIDI:{resetInput:noop},deckMIDI,controllerPerformance:{resetInput:noop},controllerMixer:{resetInput:noop},sampleVisuals:noop,midiInputs:[],midiStatus:'',$:()=>null,controllerCatalogUI:null};
vm.runInNewContext(panels.slice(panels.indexOf('  const midiInput = createMIDI({'),panels.indexOf('\n  if(s.mappings.some',panels.indexOf('  const midiInput = createMIDI({')))+'\nglobalThis.midiInput=midiInput;',context);
const snapshot=()=>({playing:deck.playing,processing:deck.processing,ownerToken:owners.get(deck.index)?.token??null,engineToken:engine.startTokens.get(deck.index),hasVoice:engine.voices.has(deck.index),owners:owners.size});
return {engine,owners,events,adapters,leader,deck,smart,context,dispatches,input,access,pressReady,ackReady,snapshot,releasePress:()=>releasePress(),releaseAck:()=>releaseAck?.()};
}

test('disconnect after deferred Sync cannot commit its late fader voice',async t=>{
const {engine,owners,events,adapters,leader,deck,smart,context,dispatches,input,access,pressReady,ackReady,snapshot,releasePress,releaseAck}=fixture(t);
const outgoing=engine.voices.get(0),outgoingRate=leader.rate;
let pendingPress;
const report={baselineHead:'e0f8bf5',case:'disconnect after queued SmartSync alignment schedules keylock start but before acknowledgement',proof:'actual FaderStart, DeckMIDIRouter, SmartSync, AudioEngine, createMIDI and extracted panels onState/app manual-position hook; controlled graph, clock and live adapter ACK; no PCM or physical device'};
try{
 await context.midiInput.connect();pendingPress=smart.press(deck);await pressReady;
 input.onmidimessage({data:Uint8Array.from([0xb0,1,64]),timeStamp:0});
 // Let the fader reach SmartSync.start's pending-press await before releasing Sync preparation.
 for(let i=0;i<15;i++)await Promise.resolve();
 report.queued=snapshot();releasePress();await ackReady;report.beforeDisconnect=snapshot();
 assert.equal(deck.processing,true);assert.notEqual(report.beforeDisconnect.ownerToken,report.beforeDisconnect.engineToken);
 input.state='disconnected';access.inputs.clear();access.onstatechange();events.push('actual panels onState disconnect dispatched');
 report.afterDisconnect=snapshot();releaseAck();await Promise.allSettled([pendingPress,...dispatches]);report.afterAck=snapshot();
 assert.equal(deck.playing,false,'Disconnected fader committed a late playing voice');assert.equal(engine.voices.has(1),false);
 assert.equal(engine.voices.get(0),outgoing);assert.equal(leader.rate,outgoingRate);
 assert.equal(adapters.every(a=>a.disposed),true,'Cancelled adapter was not disposed');
 report.cancelledWithoutVoice=true;report.events=events;
}finally{
 releasePress();releaseAck?.();await Promise.allSettled([pendingPress,...dispatches]);context.midiInput.disconnect();for(const d of [leader,deck])engine.pause(d);for(const a of adapters)await a.dispose();
 report.cleanup={voices:engine.voices.size,transforms:engine.transforms.size,owners:owners.size,playing:[leader,deck].some(d=>d.playing),allAdaptersDisposed:adapters.every(a=>a.disposed)};
 assert.deepEqual(report.cleanup,{voices:0,transforms:0,owners:0,playing:false,allAdaptersDisposed:true});
 t.diagnostic(JSON.stringify(report));
}
});
