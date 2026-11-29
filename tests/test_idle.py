import asyncio,json,time
from playwright.async_api import async_playwright
# 留守の あいだの 成果
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':393,'height':820})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.route('**/fonts.*/**',lambda r:r.abort())
        await pg.goto('http://localhost:8766/dev.html')
        sv={"opt":{"tips":False},"lv":20,"runs":10,"clear":[3,3,3,2,1,0],"sel":{"st":3,"rd":3},"idleAvg":{"pm":1,"xp":450,"gold":200},"lastActive":int(time.time()*1000)-3*3600*1000}
        await pg.evaluate("s=>{window._noSave=1;localStorage.clear();localStorage.setItem('pq3-vs',s)}",json.dumps(sv))
        await pg.reload();await pg.wait_for_timeout(1500)
        t=await pg.evaluate("document.getElementById('mbox').innerText")
        assert 'おかえりなさい' in t and '+2,400G' in t,t[:200]
        r=json.loads(await pg.evaluate("PQ3.ev('JSON.stringify({lv:SV.lv,gold:SV.gold,cap:grantIdle(20*3600e3).h,short:grantIdle(5*60e3)})')"))
        assert r['lv']==23 and r['gold']>=2400 and r['cap']==8 and r['short'] is None,r
        # 出撃で 1分あたりの 成果が 記録される
        r=json.loads(await pg.evaluate("PQ3.ev('closeModal();SV.idleAvg=null;startRun();R.t=120;R.xpTot=600;endRun(false);toCamp();closeModal();JSON.stringify(SV.idleAvg)')"))
        assert r['pm']==1 and r['xp']==300,r
        print(errs)
        await b.close()
asyncio.run(main())
