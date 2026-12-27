"本編の並び：クリップ名, スクリプト, MODE, コマ数（30fps・合計1800）"
L=[('open','a_station','open',165),('walk','a_station','walk',105),('unlock','a_station','unlock',90),('go','a_station','go',84),
('b_kokaido','b_kokaido','',81),('c_dotonbori','c_dotonbori','',93),('d_castle','d_castle','',96),('l_shinsekai','l_shinsekai','',90),('k_amemura','k_amemura','',78),('e_midosuji','e_midosuji','',84),('f_sky','f_sky','',78),('g_tsutenkaku','g_tsutenkaku','',75),('j_usj','j_usj','',105),
('h_drone','h_drone','',165),('arrive','a_station','arrive',81),('photo','a_station','photo',150),('up','a_station','up',180)]
if __name__=='__main__':
    import json,sys,math
    only=[x for x in sys.argv[2].split(',') if x] if len(sys.argv)>2 else []; step=int(sys.argv[1]); M=[]
    for c,s,m,n in L:
        if only and c not in only: continue
        k=math.ceil(n/step); 
        for i in range(k): a=round(i*n/k); b=round((i+1)*n/k); M.append(dict(clip=c,script=s,mode=m,f0=a,f1=b))
    print(json.dumps({'include':M}))
