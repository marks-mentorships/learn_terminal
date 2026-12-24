// size: 2000x1000
// The project before and after: the sales files end up together in data, the .tmp junk is gone, and report.txt exists.
const GREY='#999';
text('before',510,110,56,'middle','#555'); text('after',1490,110,56,'middle','#555');
rect(80,150,860,740,{strokeWidth:3});
text('final_challenge/',120,240,44,'start');
[['sales_jan.csv',INK],['make_report.sh',INK],['downloads/sales_feb.csv',INK],['downloads/old/sales_mar.csv',INK],
 ['downloads/old/scratch.tmp',GREY],['notes/draft.tmp',GREY],['.cache/session.tmp',GREY],['logs/',INK]]
  .forEach(([s,c],i)=>text(s,180,315+i*72,42,'start',c));
arrow([[955,520],[1000,495],[1045,520]],{strokeWidth:3.2,stroke:BLUE});
highlight(1120,262,640,215);
rect(1060,150,860,740,{strokeWidth:3});
text('final_challenge/',1100,240,44,'start');
['data/sales_jan.csv','data/sales_feb.csv','data/sales_mar.csv','make_report.sh','report.txt','notes/','logs/']
  .forEach((s,i)=>text(s,1160,315+i*72,42,'start'));
text('no .tmp files left',1500,845,44,'middle',BLUE);
text('grey = junk',510,950,40,'middle',GREY);
signature();
