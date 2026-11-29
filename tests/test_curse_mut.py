import asyncio,json
from playwright.async_api import async_playwright
# 深淵の呪い・ジョブ別記録・装備の変異
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':393,'height':820})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.route('**/fonts.*/**',lambda r:r.abort())
        await pg.goto('http://localhost:8766/dev.html')
        await pg.evaluate("window._noSave=1;localStorage.clear();localStorage.setItem('pq3-vs',JSON.stringify({opt:{tips:false},lv:60,runs:40,clear:[10,10,10,10,10,10],sel:{st:5,rd:10},endBest:3000,abyss:200}))")
        await pg.reload();await pg.wait_for_timeout(400)
        # 60分 未満では 呪いは 効かない
        r=json.loads(await pg.evaluate("PQ3.ev('closeModal();SV.curse=[\"fast\",\"hp\"];JSON.stringify({open:curseOpen(),sel:curseSel()})')"))
        assert not r['open'] and r['sel']==[],r
        r=json.loads(await pg.evaluate("PQ3.ev('SV.endBest=3700;startAbyss(0);const o={cond:R.cond,cpt:R.cpt};R.t=600;R.abyssGot=0;const a0=SV.abyss;endRun(false);o.gain=SV.abyss-a0;o.cb=SV.curseBest;o.jb=SV.endBestJ[SV.job];toCamp();closeModal();JSON.stringify(o)')"))
        assert r['cond']==['fast','hp'] and r['cpt']==5,r
        assert r['gain']==round(20*1.5),r
        assert r['cb']=={'5':600} and r['jb']==600,r
        # ステージには 呪いは 効かない
        r=await pg.evaluate("PQ3.ev('startRun();const c=R.cond;endRun(false);toCamp();closeModal();JSON.stringify(c)')")
        assert r=='null',r
        # 変異
        r=json.loads(await pg.evaluate("PQ3.ev('SV.abyss=1e5;const c={great:0,good:0,none:0,bad:0};for(let i=0;i<3000;i++){const it=makeItem(2);c[mutate(it).k]++}const it=makeItem(3);mutate(it);JSON.stringify({c,again:mutate(it),rf:refineOnce(it),rr:itemReroll(it)})')"))
        c=r['c'];n=sum(c.values())
        assert abs(c['great']/n-.15)<.03 and abs(c['good']/n-.35)<.04 and abs(c['bad']/n-.20)<.04,c
        assert r['again'] is None and r['rf'] is None and r['rr'] is False,r
        print('curse_mut',json.dumps(c));print(errs)
        assert not errs
        await b.close()
asyncio.run(main())
