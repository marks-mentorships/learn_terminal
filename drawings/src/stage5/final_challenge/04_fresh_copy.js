// size: 2000x700
// The project is a copy. Pressing x in the course window brings back a fresh one, so nothing breaks for good.
rect(140,200,640,260,{strokeWidth:3}); text('the original',460,310,54); text('kept by the course',460,390,42,'middle','#666');
highlight(1200,190,680,280);
rect(1220,200,640,260,{strokeWidth:3}); text('playground/',1540,285,50); text('final_challenge',1540,355,50); text('your copy: break it freely',1540,425,38,'middle','#666');
arrow([[800,330],[1000,285],[1200,330]],{strokeWidth:3.2,stroke:BLUE});
rect(930,110,140,110,{strokeWidth:2.8}); text('x',1000,188,64);
text('press x in the course window for a fresh copy',1000,590,50);
signature();
