import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {AudioEngine} from './engine.js';
import {createSmartSync} from './smart-sync.js';

// Actual AudioEngine/Smart Sync with the existing controlled forward adapter.
// No DSP, PCM, UI, native, listening or hardware acceptance is established.
const text=readFileSync(new URL('./sync-disengage-ownership.test.mjs',import.meta.url),'utf8');
const fixture=new Function('AudioEngine','createSmartSync',
  text.slice(text.indexOf('function fixture('),text.indexOf('\nasync function until('))+';return fixture;'
)(AudioEngine,createSmartSync);

test('failed live-Keylock loop preparation retains the committed voice and prior loop state',async t=>{
  const f=fixture(),{engine,deck,smart,acks,adapters}=f;
  // The shared fixture normally suppresses disposal to inspect route ownership.
  // Delegate to its adapter here so early destruction is observable as well.
  engine.disposeVoice=(_index,voice)=>voice.liveKeylock?.dispose();
  Object.assign(deck,{loop:false,loopIn:0,loopOut:deck.track.duration});
  t.after(async()=>{
    engine.pause(deck);
    for(const adapter of adapters)await adapter.dispose();
    assert.equal(engine.voices.size,0);
    assert.equal(engine.transforms.size,0);
    assert.equal(engine.retiringVoices.size,0);
    assert.equal(engine.syncedRateRequests.has(deck),false);
    assert.equal(smart.pending(deck),false);
    assert.equal(deck.playing,false);
    assert.equal(deck.processing,false);
    assert(adapters.every(adapter=>adapter.disposed));
  });

  const initial=smart.press(deck);
  for(let n=0;n<150&&!acks[0];n++)await Promise.resolve();
  assert.ok(acks[0],'Actual forward Keylock start must reach the controlled ACK');
  acks[0].release();await initial;
  const voice=engine.voices.get(deck.index);
  assert.equal(voice.liveKeylock,adapters[0]);
  const snapshot=()=>({
    playing:deck.playing,
    retainedVoice:engine.voices.get(deck.index)===voice,
    adapterDisposed:adapters[0].disposed,
    processing:deck.processing,
    rate:deck.rate,
    loop:deck.loop,
    loopIn:deck.loopIn,
    loopOut:deck.loopOut,
  });
  const before=snapshot();
  assert.equal(before.playing,true);
  assert.equal(before.adapterDisposed,false);
  engine.buffer=async()=>{throw Error('Controlled next-loop preparation failure');};

  await assert.rejects(engine.setLoop(deck,true,2,4),/Controlled next-loop preparation failure/);
  assert.deepEqual(snapshot(),before,
    'Failed replacement must retain committed audio/play/rate and prior loop controls');
});
