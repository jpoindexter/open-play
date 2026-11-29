// Independent same-file transport copy. Mixer gains/EQ remain per channel.
export function createInstantDouble({state,engine,load,render=()=>{},notify=()=>{}}){
 const owners=new Map(),seeking=new WeakSet();
 function seekOwn(deck,position){
  seeking.add(deck);
  // Exempt only synchronous admission of this seek; later input must still revoke Double.
  try{return engine.seek(deck,position);}finally{seeking.delete(deck);}
 }
 async function instantDouble(index,source=null){
  const deck=state.decks[index],paired=state.decks[index^1];
  source ||= paired?.track?paired:state.decks.find(d=>d!==deck&&d.track);
  if(!deck||!source?.track||source===deck){notify('Load the other deck first.');return false;}
  const track=source.track;
  // Load's synchronous entry revokes older work before this request takes ownership.
  const loading=load(index,track.id,{position:engine.position(source),skipDouble:true});
  const owner={};owners.set(index,owner);
  const valid=()=>owners.get(index)===owner&&source.track===track&&deck.track===track;
  try{
   if(!await loading)return false;
   if(!valid())return false;
   const fields=['keylock','keyShift','reverse','repeat','loop','loopIn','loopOut'];
   for(const field of fields)deck[field]=source[field];
   deck.sync=!!source.sync;deck.syncRole=source.sync?'secondary':null;
   await engine.setRate(deck,source.rate);
   if(!valid())return false;
   if(source.playing){
    await engine.start(deck,{isCurrent:valid,positionAt:when=>{
     if(!valid()||!source.playing)throw new DOMException('Instant Double source changed.','AbortError');
     return engine.voiceClock(source,engine.voices.get(source.index))(when);
    }});
   }else await seekOwn(deck,engine.position(source));
   if(!valid())return false;render(deck);return true;
  }finally{if(owners.get(index)===owner)owners.delete(index);}
 }
 return Object.assign(instantDouble,{cancelDeck:d=>owners.delete(d.index),manipulated:d=>{if(!seeking.has(d))owners.delete(d.index);},pending:d=>owners.has(d.index)});
}
