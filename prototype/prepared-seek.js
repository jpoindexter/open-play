// Keep committed rendered audio until a replacement seek is prepared and owned.
export function prepareRenderedSeek(engine,deck,target){
 const voice=engine.voices.get(deck.index),track=deck.track;
 if(!deck.playing||(!voice?.renderWindow&&!voice?.gridTimeline))return null;
 const position=Math.max(0,Math.min(track.duration,target));
 // Track endpoints retain the established seek/stop semantics.
 if(!Number.isFinite(position)||position<=0||position>=track.duration)return null;
 const prior=engine.voiceClock(deck,voice);
 engine.cancelDeckScratchRequest(deck);
 deck.position=position;
 const pending=engine.start(deck,{priorClock:prior,positionAt:()=>position});
 const token=engine.startTokens.get(deck.index);
 return pending.catch(error=>{
  if(deck.track===track&&engine.voices.get(deck.index)===voice&&engine.startTokens.get(deck.index)===token)
   deck.position=prior(engine.ctx.currentTime);
  throw error;
 });
}
