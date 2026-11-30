// Smart Sync grid validation and source-time alignment; no transport ownership.
import {createBeatgrid,gridBPM} from './beatgrid.js';
const modulo = (value, divisor) => ((value % divisor) + divisor) % divisor;
export const hasBeatgrid = track => !!track && Number.isFinite(track.grid) && Number.isFinite(track.bpm) && track.bpm > 0;
export function beatPosition(track, position) {
  return hasBeatgrid(track) ? modulo(createBeatgrid(track).beatAt(position),4) : null;
}
export function requireGrid(track) {
  if (!hasBeatgrid(track)) throw new Error('Add or analyze a beatgrid before using Smart Sync.');
  if (track.gridMarkers?.length && !track.gridWarpMarkers?.length) throw new Error('Legacy marker annotations need tempo values before warped Smart Sync.');
  createBeatgrid(track);
}
export function loopBounds(deck){
  if(!deck.loop)return null;
  const start=deck.loopIn,end=deck.loopOut;
  if(!Number.isFinite(start)||!Number.isFinite(end)||start<0||end>deck.track.duration||end<=start)throw new RangeError('Invalid Smart Sync loop bounds.');
  return{start,end};
}
export function barCompatible(deck){
  if(!deck.loop)return true;
  const grid=createBeatgrid(deck.track),span=grid.beatAt(deck.loopOut)-grid.beatAt(deck.loopIn);
  return span>0&&Math.round(span/4)>=1&&Math.abs(span/4-Math.round(span/4))<1e-6;
}
export function alignedBarPosition(track,position,primaryTrack,primaryPosition,loop=null){
  const phase=beatPosition(primaryTrack,primaryPosition),grid=createBeatgrid(track),ownBeat=grid.beatAt(position);
  const from=loop?.start??0,to=loop?.end??track.duration;
  if(from<0||to>track.duration||to<=from)throw new RangeError('Invalid Smart Sync alignment bounds.');
  const first=Math.ceil((grid.beatAt(from)-phase)/4),last=Math.ceil((grid.beatAt(to)-phase)/4)-1;
  const bar=Math.min(last,Math.max(first,Math.round((ownBeat-phase)/4)));
  const candidates=[bar,bar-1,bar+1].filter(n=>n>=first&&n<=last).map(n=>grid.timeAt(n*4+phase))
    .filter(p=>p>=from&&p<to).sort((a,b)=>Math.abs(a-position)-Math.abs(b-position));
  if(!candidates.length)throw new Error('No bar position can be aligned within this track or active loop.');
  return candidates[0];
}
export function matchedRate(deck,primary,{engine,targetBPM}) {
    const rate = (targetBPM || gridBPM(primary.track,engine.position(primary))*engine.audibleRate(primary)) / deck.track.bpm;
    if (!Number.isFinite(rate) || rate < .25 || rate > 4) throw new Error('The matched tempo is outside the current transport range.');
    return rate;
  }
