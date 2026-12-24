// size: 2000x950
// man opens a viewer. Five keys are enough: space, b, /word, n, and q to get out.
text('$ man ls',560,100,58);
rect(100,150,920,580);
text('LS(1)  General Commands Manual',130,225,38,'start');
text('NAME',130,315,40,'start'); text('ls - list directory contents',190,380,40,'start');
text('SYNOPSIS',130,470,40,'start'); text('ls [-flags] [file ...]',190,535,40,'start');
text(':',130,700,50,'start');
text('you are inside the manual',600,820,50,'middle',BLUE);
arrow([[430,765],[290,728],[170,708]],{stroke:BLUE,strokeWidth:3.2});
const keys=[['space','next page'],['b','back a page'],['/word','search'],['n','next match'],['q','quit']];
highlight(1110,655,700,105);
keys.forEach((k,i)=>{const y=260+i*115;
  rect(1130,y-65,210,90,{strokeWidth:2.8}); text(k[0],1235,y,50);
  arrow([[1360,y-20],[1400,y-35],[1440,y-20]],{strokeWidth:2.6}); text(k[1],1470,y,52,'start');});
signature();
