# 저사양 기기 최적화를 app.js(빌드된 파일)에 연결 — perf.js 와 함께 씀.   python3 tools/patch_perf.py app.js
# 정확한 문자열 바꾸기. 각 문자열은 한 번만 나와야 함. 다시 실행해도 안전(이미 있으면 건너뜀).
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
R = [
 # 부품 그림: 저장한 그림이 있으면 그리지 않음
 ('async function Kg(n,e,t=128){let i=`${n}:${e}:${t}`;if(ig.has(i))return ig.get(i);',
  'async function Kg(n,e,t=128){let i=`${n}:${e}:${t}`;if(ig.has(i))return ig.get(i);{let __c=window.__thumbGet&&await window.__thumbGet(i);if(__c)return ig.set(i,__c),__c}'),
 ('let o=Dh.domElement.toDataURL("image/png");return ic.remove(r),ig.set(i,o),o}',
  'let o=Dh.domElement.toDataURL("image/png");return ic.remove(r),ig.set(i,o),window.__thumbPut&&window.__thumbPut(i,o),(window.__thumbAll||(window.__thumbAll={}))[i]=o,o}'),
 # 화면에 보이는 칸부터 그림
 ('for(sg=!0;Ag.length;){let n=Ag.shift();',
  'for(sg=!0;Ag.length;){let n=window.__thumbPick?window.__thumbPick(Ag):Ag.shift();'),
 # 조립 화면: 가만히 있으면 덜 자주 그림
 ('Sg||(bc(),Ds.update(),As.render(Ni,Xn)),requestAnimationFrame(Mg)}',
  'Sg||(bc(),Ds.update(),(!window.__rmRenderOk||window.__rmRenderOk("cad"))&&As.render(Ni,Xn)),requestAnimationFrame(Mg)}'),
 # 시뮬레이터: 프로그램이 돌거나 로봇이 움직이면 늘 그림
 ('Mi.update(),hc.render(Mn,wi),n-sx>120',
  'Mi.update(),(!window.__rmRenderOk||window.__rmRenderOk("sim",q.running||q.training,Te.x+","+Te.z+","+Te.th+","+q.wheelAngL+","+q.wheelAngR))&&hc.render(Mn,wi),n-sx>120'),
 # 가벼운 모드: 해상도 배율 1
 ('As=new Gr({canvas:Qt,antialias:!0,alpha:!0});As.setPixelRatio(Math.min(devicePixelRatio,2));',
  'As=new Gr({canvas:Qt,antialias:!window.__rmLite,alpha:!0});As.setPixelRatio(Math.min(devicePixelRatio,window.__rmLite?1:2));'),
 ('hc=new Gr({canvas:n,antialias:!0,preserveDrawingBuffer:!0}),hc.setPixelRatio(Math.min(devicePixelRatio,2)),',
  'hc=new Gr({canvas:n,antialias:!window.__rmLite,preserveDrawingBuffer:!0}),hc.setPixelRatio(Math.min(devicePixelRatio,window.__rmLite?1:2)),'),
]
n = 0
for a, b in R:
    if b in s:
        continue
    c = s.count(a)
    if c != 1:
        sys.exit(f'패치 실패 ({c}번 나옴): {a[:70]}')
    s = s.replace(a, b)
    n += 1
open(p, 'w', encoding='utf-8').write(s)
print(f'{n}개 바꿈')
