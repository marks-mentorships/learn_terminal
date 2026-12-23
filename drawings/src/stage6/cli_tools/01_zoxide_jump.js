// size: 2000x1000
// cd airflow fails in plain cd, but zoxide looks in the folders it remembers and jumps to ~/work/airflow.
rect(120,180,860,130); text('~/work/dbt $ cd airflow',550,262,46);
rect(1230,180,650,130); text('~/work/airflow',1555,262,46);
arrow([[990,243],[1100,222],[1220,243]]);
text('zoxide remembers where you have been',1000,440,40,'middle','#888');
['~/work/dbt','~/work/airflow','~/projects/dbt-Fundamental','~/Downloads'].forEach((d,i)=>{const y=482+i*90;
  if(i===1)highlight(602,y-10,790,90);
  rect(620,y,760,72,{strokeWidth:2.6}); text(d,1000,y+50,40);});
arrow([[900,317],[1380,385],[1520,450],[1395,598]],{stroke:BLUE,strokeWidth:2.6});
text('no airflow folder here? zoxide jumps to the one you meant',960,905,46);
signature();
