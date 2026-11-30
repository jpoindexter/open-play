import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdirSync,writeFileSync} from 'node:fs';
import {AudioEngine} from './engine.js';
import {createCueHolds} from './holds.js';

// Actual Cue/engine ownership; controlled graph/clock, not audio or native input.
function fixture(playing=false){
 const bus=()=>({gain:{value:1,setTargetAtTime(v){this.value=v;}},connect(){},disconnect(){}});
 const engine=new AudioEngine(),track={id:'owned',title:'Owned',bpm:120,duration:48,cues:[{position:8},{position:12}],plays:0,analyzed:true};
 const d={index:0,track,position:2,cue:2,rate:1,playing:false,repeat:false,mode:'INT',keylock:false,keyShift:0,loop:false,reverse:false,slip:true};
 engine.ctx={currentTime:1,sampleRate:48000,createGain:bus,createBufferSource:()=>({playbackRate:{value:1},connect(){},disconnect(){},start(){},stop(){}})};
 engine.nodes=Array.from({length:4},()=>({deckInput:bus(),gain:bus(),high:bus(),filter:bus(),level:1,trim:1}));
 engine.buffers.set(track.id,{duration:48,sampleRate:48000});engine.resume=async()=>{};engine.applyChannelFX=async()=>{};
 const holds=createCueHolds({engine,state:{decks:[d]},quantized:(_,p)=>p,record(){},persist(){},render(){},notify:m=>assert.fail(m)});
 return{engine,d,holds,playing};
}
test('overlapping cue holds preserve paused origin, release order and explicit Play latch',async()=>{
 const report=[];
 for(const mode of ['temporary-first','older-release-first','newer-release-first','explicit-play-latch','already-playing']){
  const {engine,d,holds}=fixture();
  try{
   if(mode==='already-playing')await engine.start(d);
   // Existing hot cues can overlap both a paused audition and running playback.
   await holds.press('key:Digit1',d,mode==='temporary-first'?null:0);
   if(mode==='explicit-play-latch')assert.equal(holds.latch(d),true);
   await holds.press('key:Digit2',d,1);
   const order=mode==='newer-release-first'?['key:Digit2','key:Digit1']:['key:Digit1','key:Digit2'];
   for(const key of order)await holds.release(key);
   const expected=mode==='explicit-play-latch'||mode==='already-playing';
   const row={mode,playing:d.playing,voice:engine.voices.has(0),position:engine.position(d),slipOrigin:!!d.slipOrigin};report.push(row);
   assert.equal(d.playing,expected,'All Cue releases must preserve the original transport intent: '+mode);
   assert.equal(engine.voices.has(0),expected,'Voice must agree with transport');
   if(!expected){assert.equal(d.position,12);assert.equal(!!d.slipOrigin,false,'Paused auditions must not create an audible Slip origin');}
   assert.equal(holds.latch(d),false,'Released holds cannot intercept a later Play');
  }finally{engine.pause(d);}
 }
 mkdirSync('local-evidence/core158-cue-overlap',{recursive:true});
 writeFileSync('local-evidence/core158-cue-overlap/focused-result.json',JSON.stringify({scope:'Actual Cue/engine, controlled graph/clock only',cases:report},null,2)+'\n');
});
