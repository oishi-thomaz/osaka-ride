"本編の並び：クリップ名, スクリプト, MODE, コマ数（30fps・合計1800）"
L=[('open','a_station','open',165),('walk','a_station','walk',105),('unlock','a_station','unlock',90),('go','a_station','go',84),
('b_kokaido','b_kokaido','',81),('c_dotonbori','c_dotonbori','',93),('d_castle','d_castle','',96),('l_shinsekai','l_shinsekai','',90),('k_amemura','k_amemura','',78),('e_midosuji','e_midosuji','',84),('f_sky','f_sky','',78),('g_tsutenkaku','g_tsutenkaku','',75),('j_usj','j_usj','',105),
('h_drone','h_drone','',165),('arrive','a_station','arrive',81),('photo','a_station','photo',150),('up','a_station','up',180)]
# 京都（冒頭の見せ場は edit_ky.py で差し込む）
K=[('k_open','y_station','open',64),('k_walk','y_station','walk',20),('k_unlock','y_station','unlock',40),('k_go','y_station','go',30),
('y_fushimi','y_fushimi','',70),('y_yasaka','y_yasaka','',66),('y_kiyomizu','y_kiyomizu','',72),('y_hanami','y_hanami','',63),('y_ponto','y_ponto','',60),('y_minami','y_minami','',66),('y_heian','y_heian','',66),('y_nijo','y_nijo','',63),('y_kinkaku','y_kinkaku','',72),('y_take','y_take','',66),('y_togetsu','y_togetsu','',69),('y_toji','y_toji','',66),
('y_drone','y_drone','',150),('k_arrive','y_station','arrive',60),('k_photo','y_station','photo',120),('k_up','y_station','up',150)]
# 長崎
N=[('na_open','n_station','open',64),('na_walk','n_station','walk',20),('na_unlock','n_station','unlock',40),('na_go','n_station','go',30),
('n_shinchi','n_shinchi','',69),('n_megane','n_megane','',69),('n_tram','n_tram','',69),('n_dejima','n_dejima','',60),('n_oura','n_oura','',69),('n_oranda','n_oranda','',63),('n_glover','n_glover','',66),('n_megami','n_megami','',69),('n_gunkan','n_gunkan','',75),('n_inasa','n_inasa','',75),
('n_drone','n_drone','',150),('na_arrive','n_station','arrive',60),('na_photo','n_station','photo',120),('na_up','n_station','up',150)]
# 吹田
S=[('su_open','s_station','open',64),('su_walk','s_station','walk',20),('su_unlock','s_station','unlock',40),('su_go','s_station','go',30)]+[(n,n,'',f) for n,f in(('s_sakura',75),('s_wheel',75),('s_stadium',72),('s_esaka',66),('s_kandai',63),('s_hama',69),('s_beer',66),('s_take',66),('s_danchi',69),('s_drone',150))]+[('su_arrive','s_station','arrive',60),('su_photo','s_station','photo',120),('su_up','s_station','up',150)]
# 広島
H=[('hi_open','h_station','open',64),('hi_walk','h_station','walk',20),('hi_unlock','h_station','unlock',40),('hi_go','h_station','go',30)]+[(n,n,'',f) for n,f in(('h_peace',69),('h_castle',66),('h_shukkei',66),('h_hondori',60),('h_tram',69),('h_okonomi',66),('h_nagare',69),('h_mazda',72),('h_ogon',69),('h_torii',81),('h_momiji',150))]+[('hi_arrive','h_station','arrive',60),('hi_photo','h_station','photo',120),('hi_up','h_station','up',150)]
# 神戸
O=[('kb_open','ko_station','open',64),('kb_walk','ko_station','walk',20),('kb_unlock','ko_station','unlock',40),('kb_go','ko_station','go',30)]+[(n,n,'',f) for n,f in(('ko_kitano',60),('ko_ikuta',60),('ko_kyoryu',60),('ko_motomachi',57),('ko_nankin',63),('ko_steak',57),('ko_harbor',63),('ko_ohashi',60),('ko_rokko',63),('ko_arima',60),('ko_maya',60),('ko_akashi',72),('ko_ship',150))]+[('kb_arrive','ko_station','arrive',60),('kb_photo','ko_station','photo',120),('kb_up','ko_station','up',150)]
NF={x[0]:x[3] for x in L+K+N+S+H+O}
if __name__=='__main__':
    import json,sys,math; B={c for c,*_ in L+N+H} # 大阪・長崎・広島は黒人、ほかは金髪
    only=[x for x in sys.argv[2].split(',') if x] if len(sys.argv)>2 else []; step=int(sys.argv[1]); M=[]
    if only and '@' in only[0]: # 足りないコマだけ：クリップ@始め-終わり
        I={c:(s,m) for c,s,m,_ in L+K+N+S+H+O}
        for x in only:
            c,r=x.split('@'); p,q=map(int,r.split('-')); k=math.ceil((q-p)/step)
            for i in range(k): M.append(dict(clip=c,script=I[c][0],mode=I[c][1],f0=p+round(i*(q-p)/k),f1=p+round((i+1)*(q-p)/k)))
        print(json.dumps({'include':[dict(x,hero='black' if x['clip'] in B else 'white') for x in M]})); sys.exit()
    for c,s,m,n in ({'kyoto':K,'nagasaki':N,'suita':S,'hiroshima':H,'kobe':O}.get(sys.argv[3] if len(sys.argv)>3 else '',L)):
        if only and c not in only: continue
        k=math.ceil(n/step); 
        for i in range(k): a=round(i*n/k); b=round((i+1)*n/k); M.append(dict(clip=c,script=s,mode=m,f0=a,f1=b))
    print(json.dumps({'include':[dict(x,hero='black' if x['clip'] in B else 'white') for x in M]}))
