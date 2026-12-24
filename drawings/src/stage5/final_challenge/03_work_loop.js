// size: 2000x900
// How to work without a recipe: look first, do one thing, check it, press v, and repeat for the next goal.
const box=(x,y,w,h,s,sz=60,o)=>{rect(x,y,w,h,o);text(s,x+w/2,y+h/2+sz*0.33,sz,'middle');};
highlight(1230,540,540,150);
box(250,150,500,110,'look first'); box(1250,150,500,110,'do one thing'); box(1250,560,500,110,'check it'); box(250,560,500,110,'press v');
text('ls -la, cat README.txt',500,320,44,'middle','#555'); text('one goal, not four',1500,320,44,'middle','#555');
text('ls, cat, find',1500,730,44,'middle','#555'); text('PASS or FAIL for each goal',500,730,44,'middle','#555');
arrow([[770,200],[1000,150],[1240,200]],{strokeWidth:3});
arrow([[1500,350],[1540,450],[1500,550]],{strokeWidth:3});
arrow([[1240,640],[1000,690],[770,640]],{strokeWidth:3});
arrow([[500,550],[460,440],[500,350]],{strokeWidth:3.2,stroke:BLUE});
text('one goal at a time',1000,450,64);
signature();
