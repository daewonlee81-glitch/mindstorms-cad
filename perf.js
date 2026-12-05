// perf.js — 저사양 기기(태블릿 · 오래된 PC)에서도 부드럽게 (app.js 보다 먼저 불러옴, tools/patch_perf.py 가 app.js 에 연결)
//  1) 부품 그림(팔레트 썸네일): 미리 만들어 둔 thumbs.json → 이 브라우저에 저장한 그림(IndexedDB) → 없을 때만 새로 그림
//     (예전에는 열 때마다 87개를 새로 그려 빠른 PC 에서도 25초 동안 바빴고, 큰 부품 하나는 15초 동안 화면이 멈춤)
//  2) 3D 화면: 2초 동안 마우스 · 터치 · 키 입력이 없고 움직이는 것이 없으면 1초에 4번만 다시 그림 (입력이 오면 바로 원래대로)
//  3) 가벼운 모드(워드블럭 에디터와 같은 rm.lite 설정 · 메모리 4GB 이하 · 코어 2개 이하): 화면 해상도 배율 1
(() => {
  // ── 가벼운 모드 ──
  let lite = false;
  try {
    const q = new URLSearchParams(location.search).get('lite');
    if (q === '1' || q === '0') localStorage.setItem('rm.lite', q);
    const s = localStorage.getItem('rm.lite');
    lite = s === '1' || (s !== '0' && ((navigator.deviceMemory || 8) <= 4 || (navigator.hardwareConcurrency || 8) <= 2 || !!navigator.connection?.saveData));
  } catch (e) { /* 무시 */ }
  window.__rmLite = lite;
  if (lite) document.documentElement.classList.add('lite');

  // ── 입력이 없는 시간 ──
  let lastInput = performance.now();
  const poke = () => { lastInput = performance.now(); };
  for (const ev of ['pointerdown', 'pointermove', 'wheel', 'keydown', 'touchstart', 'touchmove', 'resize']) addEventListener(ev, poke, { passive: true, capture: true });
  const last = {};
  /** 이번 프레임에 그릴까? force = 프로그램 실행 중 등, state = 바뀌면 그려야 하는 값(로봇 위치 등) */
  window.__rmRenderOk = (key, force, state) => {
    const now = performance.now();
    const L = (last[key] ||= { t: 0, s: undefined });
    if (force || state !== L.s || now - lastInput < 2000 || now - L.t >= 250 || document.hidden) {
      L.t = now;
      L.s = state;
      return true;
    }
    return false;
  };
  window.__rmPoke = poke;

  // ── 부품 그림 저장 ──
  const VER = 1; // 그리는 방법이 바뀌면 올림 (저장한 그림을 버림)
  let pre = null;
  const preload = () => (pre ||= fetch('thumbs.json?v=' + VER).then((r) => (r.ok ? r.json() : {})).catch(() => ({}))).then((j) => j.v === VER ? j.t || {} : {});
  let dbp = null;
  const db = () => (dbp ||= new Promise((ok) => {
    try {
      const r = indexedDB.open('rm-cad-thumbs', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('t');
      r.onsuccess = () => ok(r.result);
      r.onerror = () => ok(null);
    } catch (e) { ok(null); }
  }));
  const idb = async (mode, fn) => {
    const d = await db();
    if (!d) return undefined;
    return new Promise((ok) => {
      try {
        const tx = d.transaction('t', mode);
        const req = fn(tx.objectStore('t'));
        tx.oncomplete = () => ok(req && req.result);
        tx.onerror = tx.onabort = () => ok(undefined);
      } catch (e) { ok(undefined); }
    });
  };
  window.__thumbGet = async (key) => {
    const p = await preload();
    if (p[key]) return p[key];
    return (await idb('readonly', (s) => s.get(VER + ':' + key))) || null;
  };
  window.__thumbPut = (key, url) => { idb('readwrite', (s) => s.put(url, VER + ':' + key)); };
  // 화면에 보이는 칸부터
  window.__thumbPick = (q) => {
    const H = innerHeight, W = innerWidth;
    for (let i = 0; i < q.length; i++) {
      const el = q[i].el;
      if (!el.isConnected) continue;
      const r = el.getBoundingClientRect();
      if (r.width && r.bottom > 0 && r.top < H && r.right > 0 && r.left < W) return q.splice(i, 1)[0];
    }
    return q.shift();
  };
  window.__thumbDump = () => window.__thumbAll || {};
})();
