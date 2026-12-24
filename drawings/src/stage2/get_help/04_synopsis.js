// size: 2000x850
// How to read a SYNOPSIS line: the command, then flags and files in square brackets, which you may leave out.
text('SYNOPSIS',1000,110,60,'middle','#555');
highlight(470,200,800,150);
text('ls',300,310,120); text('[ -a -l -h ... ]',870,310,96); text('[ file ... ]',1570,310,96);
arrow([[300,520],[290,450],[300,380]],{strokeWidth:2.8}); text('the command',300,590,50);
arrow([[870,520],[860,450],[870,380]],{strokeWidth:2.8,stroke:BLUE}); text('flags',870,590,54); text('[ ] = you may leave it out',870,660,44,'middle','#555');
arrow([[1570,520],[1560,450],[1570,380]],{strokeWidth:2.8}); text('what to list',1570,590,50); text('... = one or more',1570,660,44,'middle','#555');
signature();
