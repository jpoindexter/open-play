import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import vm from 'node:vm';
import {AudioEngine} from './engine.js';
import {createSmartSync} from './smart-sync.js';
import {createManualLoops} from './manual-loops.js';

// Actual engine/KeylockRenderer with an existing generated loop and controlled
// Worker/graph. No real DSP, PCM, UI, native, listening or hardware acceptance.
const source=readFileSync(new URL('./manual-loop-ownership.test.mjs',import.meta.url),'utf8');
const setup=source.slice(source.indexOf('async function fixture(){'),source.indexOf('\nfor(const action'))
 .replaceAll('import.meta.url',JSON.stringify(new URL('./manual-loop-ownership.test.mjs',import.meta.url).href));
const fixture=new Function('assert','vm','AudioEngine','createSmartSync','createManualLoops','readFileSync',setup+';return fixture;')
 (assert,vm,AudioEngine,createSmartSync,createManualLoops,readFileSync);
const evidenceDirectory=new URL('../local-evidence/core156-transport/',import.meta.url);
function save(name,value){mkdirSync(evidenceDirectory,{recursive:true});writeFileSync(new URL(name,evidenceDirectory),JSON.stringify(value,null,2)+'\n');}
function snapshot(f,voice){return{playing:f.deck.playing,processing:f.deck.processing,retainedVoice:f.engine.voices.get(0)===voice,
 position:f.engine.position(f.deck),voiceCount:f.engine.voices.size,starts:f.starts.length,loop:f.deck.loop,loopIn:f.deck.loopIn,loopOut:f.deck.loopOut};}

test('failed rendered-loop seek retains committed audio and a fresh seek remains usable',async t=>{
 const f=await fixture(),{engine,deck}=f,voice=engine.voices.get(0),before=snapshot(f,voice);
 t.after(()=>f.cleanup());
 const pending=engine.seek(deck,5),rejected=assert.rejects(pending,/Controlled cold seek renderer failure/);
 await f.reached;const during=snapshot(f,voice);
 f.jobs[1].worker.onerror({message:'Controlled cold seek renderer failure'});await rejected;
 const after=snapshot(f,voice);save('seek-failure-result.json',{before,during,after});
 assert.equal(during.retainedVoice,true,'Cold seek preparation must retain old audio until its replacement commits');
 assert.equal(during.playing,true);assert.equal(after.playing,true);assert.equal(after.retainedVoice,true);
 assert.equal(after.position,before.position,'Rejected seek must retain the audible clock');
 assert.equal(after.processing,false);assert.equal(after.starts,before.starts);
 assert.equal(after.loop,before.loop);assert.equal(after.loopIn,before.loopIn);assert.equal(after.loopOut,before.loopOut);
 f.releaseRenders();await engine.seek(deck,5.5);
 assert.notEqual(engine.voices.get(0),voice);assert.equal(deck.playing,true);assert.equal(deck.processing,false);
 assert.equal(deck.position,5.5);assert.equal(f.starts.length,before.starts+1);assert.equal(engine.transforms.size,0);
});

test('Stop during rendered-loop seek cannot be rolled back or queue a restart',async t=>{
 const f=await fixture(),{engine,deck}=f;t.after(()=>f.cleanup());
 const pending=engine.seek(deck,5);await f.reached;
 engine.pause(deck);const stopped={position:deck.position,token:engine.startTokens.get(0),starts:f.starts.length};
 f.releaseRenders();await pending;
 assert.equal(deck.playing,false);assert.equal(deck.processing,false);assert.equal(engine.voices.size,0);
 assert.equal(deck.position,stopped.position);assert.equal(engine.startTokens.get(0),stopped.token);
 assert.equal(f.starts.length,stopped.starts);assert.equal(engine.transforms.size,0);
 save('seek-stop-result.json',{stopped,after:{playing:deck.playing,position:deck.position,token:engine.startTokens.get(0),starts:f.starts.length}});
});
