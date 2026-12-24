// size: 2000x950
// ls --help fails on a Mac and prints every flag on WSL. man ls works on both.
function win(x,y,w,h,t){rect(x,y,w,h); line(x,y+60,x+w,y+60,{strokeWidth:2});ell(x+40,y+30,20,20,{strokeWidth:2});ell(x+80,y+30,20,20,{strokeWidth:2});text(t,x+w-30,y+44,38,'end','#666');}
win(80,120,880,470,'Mac');
text('$ ls --help',120,270,48,'start');
text('ls: unrecognized option',120,360,42,'start');
text('usage: ls [-ABCFGH...] [file ...]',120,440,42,'start');
win(1040,120,880,470,'WSL');
text('$ ls --help',1080,270,48,'start');
text('Usage: ls [OPTION]... [FILE]...',1080,360,42,'start');
text('-a, --all  do not ignore entries',1080,440,38,'start');
text('-l  use a long listing format',1080,510,38,'start');
text('...',1080,560,38,'start');
text('only one usage line',520,670,46,'middle','#555'); text('every flag',1480,670,46,'middle','#555');
highlight(560,760,880,110);
text('man ls works on both',1000,840,64);
signature();
