// size: 2000x800
// An error message has three parts split by colons: who is talking, about what, and what went wrong.
rect(140,90,1720,300,{strokeWidth:3.6});
text('$ ls photoz',200,190,58,'start');
highlight(880,255,860,100);
text('ls:',200,320,62,'start'); text('photoz:',480,320,62,'start'); text('No such file or directory',900,320,62,'start');
[[250,'who is talking'],[600,'about what'],[1310,'what went wrong']].forEach(([x,s],i)=>{
  arrow([[x,520],[x-10,470],[x,410]],{strokeWidth:2.8,stroke:i===2?BLUE:INK}); text(s,x,590,50);});
text('read all three parts before you type again',1000,720,48,'middle','#555');
signature();
