/* THE BEAT YOU CAN SEE (her 19 Dec 08:04-08:05): one row of count cells; a coral square stands on the cell that sounds now.
   Big beats are big cells, the parts of a beat small ones, beat 1 the strongest. Shared by every piece page (inlined by the generators).
   PBBeat(host, words) -> row; row.at(cells) draws a bar; row.light(i, late) puts the square on cell i; row.off() clears it.
   cells: [{w:'1', b:1 big | 0 small, s:1 the first beat}]; late = seconds between the cell's own time and this frame, at = the cell's time on the audio clock (the checks read PBBeat.log). */
(function(){
function Row(h){this.h=h;this.key='';this.cur=-1;h.classList.add('beat');h.setAttribute('aria-hidden','true')}
Row.prototype.at=function(cs){var k=cs.map(function(c){return c.w+c.b+(c.s||0)}).join('|');if(k===this.key)return;this.key=k;this.cur=-1;
 this.h.innerHTML=cs.map(function(c){return'<span class="bt'+(c.b?' bb':'')+(c.s?' one':'')+'"><b>'+c.w+'</b></span>'}).join('');this.c=[].slice.call(this.h.children)};
Row.prototype.light=function(i,late,tag,at){if(i===this.cur&&tag===this.tag)return;if(this.c[this.cur])this.c[this.cur].classList.remove('on');this.cur=i;this.tag=tag;if(this.c[i]){this.c[i].classList.add('on');if(late!=null)PBBeat.log.push([tag,i,late,at])}};
Row.prototype.off=function(){if(this.c&&this.c[this.cur])this.c[this.cur].classList.remove('on');this.cur=-1;this.tag=null};
window.PBBeat=function(h){return h.pbRow||(h.pbRow=new Row(h))};PBBeat.log=[];
})();
