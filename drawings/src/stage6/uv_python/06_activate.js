// size: 2000x900
// Activating is PATH plus source: .venv/bin goes to the front of PATH, so python is now the one in .venv.
const row=(y,label,dirs)=>{text(label,90,y+72,50,'start','#555');dirs.forEach(([d,x])=>{rect(x,y,370,110,{strokeWidth:2.8});text(d,x+185,y+70,46);});};
row(110,'PATH before',[['/usr/local/bin',900],['/usr/bin',1310]]);
arrow([[660,240],[620,320],[660,400]],{strokeWidth:3.2,stroke:BLUE});
text('source .venv/bin/activate',720,340,54,'start');
highlight(470,418,410,136);
row(430,'PATH after',[['.venv/bin',490],['/usr/local/bin',900],['/usr/bin',1310]]);
arrow([[675,680],[690,620],[675,560]],{strokeWidth:3});
text('python is found here first',675,740,48);
text('searched left to right',1500,660,42,'middle','#666');
arrow([[1180,600],[1430,615],[1680,600]],{strokeWidth:2});
signature();
