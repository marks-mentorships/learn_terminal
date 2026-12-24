// size: 2000x900
// Stuck on a flag? Look in three places, in this order: the error message, the manual, the tool's own --help.
person(270,840,{pose:'think',look:1,mood:'unsure',s:0.9});
text('which flag was it?',470,110,52,'middle','#555');
const rows=[['1. the error message','it says what went wrong'],['2. man ls','the manual on your computer'],['3. uv --help','the short summary of a tool']];
highlight(930,110,900,190);
rows.forEach((r,i)=>{const y=120+i*250;
  rect(950,y,860,170,{strokeWidth:2.8}); text(r[0],1380,y+75,56); text(r[1],1380,y+138,40,'middle','#555');
  arrow([[470,430],[700,y+65+(i-1)*20],[930,y+85]],{strokeWidth:2.8,stroke:i===0?BLUE:INK});});
signature();
