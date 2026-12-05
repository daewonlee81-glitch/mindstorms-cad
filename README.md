# 로보메이커스 캐드 (RoboMakers CAD)

LEGO® EV3 · SPIKE 부품으로 로봇을 조립하고, 스텝별 **조립카드**를 만드는 웹 CAD입니다. 설치 없이 브라우저에서 실행됩니다.

**바로 사용하기:** https://daewonlee81-glitch.github.io/mindstorms-cad/

## 주요 기능
- EV3 Core/Expansion/Home, SPIKE Prime/Expansion/Essential, Robot Inventor 세트 부품 (LDraw 라이브러리 기반)
- ESP32 DevKitC · DevKit V1, Arduino Uno · Nano 보드, Geekservo 서보 모터
- 핀홀·액슬·스터드 자석 스냅, 우클릭 좌표 편집, 되돌리기
- 편집하면서 실시간 조립카드 생성, 이전 스텝 회색 표시, 카드별 시점 조절
- `.ldr` 저장/열기 (LeoCAD · LDCad · BrickLink Studio 호환), 카드 ZIP(PNG + 인쇄용 HTML) 저장
- 부품 팔레트에서 드래그해 놓기, 브릭 사용량(보유 수량 대비) 카운트
- **로봇 시뮬레이터**: 위쪽 `CAD | 로봇 시뮬레이터` 토글로 전환, SPIKE 워드 블록 스타일 블록코딩으로 만든 로봇을 매트 위에서 움직이기 (라인·격자·색깔·장애물 매트, 컬러·거리·힘 센서)
- 허브 화면: SPIKE Prime 5×5 라이트 매트릭스(이미지·글자 스크롤·픽셀), EV3 LCD, SPIKE Essential(화면 없음 — 버튼 불빛만)
- **물리엔진 모드**(Rapier): 무게·마찰·충돌·넘어짐 계산, 바퀴 미끄러짐과 모터 정지(스톨) 반영
- **경기장**: RoboRAVE 스모(Ø80cm), WRL 로봇 배틀 오델로, 축구(MRC 120×180), RoboRAVE 라인 팔로우 ES·MS·HS, Junior Botball Field A, **JBC 2025 중국 결선 과제**(루키 12 · 어드밴스드 12, 캔·캔 묶음·종이 상자·EVA 블록 배치, 무작위 배치 과제 지원), SPIKE 에센셜 숫자 경기장
- **UMC 미지 미션 챌린지**: 당일 공개형 미션 연습 경기장 5종(바코드 내비게이터 · 사다리 세기 · 컵 밀기 · 도형 탐정 · 10cm 앞에 서기), 주니어·시니어 과제 구분, Robofest 게임과 같은 182×75cm 테이블, 📖 단계별 미션 설명, 경기장을 고르거나 점수판의 🎲 새 배치를 누를 때마다 무작위 배치, 런당 2분 타이머와 실시간 자동 채점. 📥 수업 도면의 `UMC 예제`에 미션별 예제 프로그램 10개
- **Robofest 2027 Game · RoboPetCare**: 182×75cm 테이블 경기장(사료 디스펜서·펫호텔·화장실·강아지와 공원·우편함·집의 너트·고양이 2마리·동물병원·미용실), UTF(시작 방향·고양이 배치·출발선 X·종료 과제와 문제) 무작위 공개, 스코어카드 100점 기준 자동 채점, 주니어·시니어
- **Robofest 2027 Vcc · Deep Safari 시뮬레이터** ([vcc.html](https://daewonlee81-glitch.github.io/mindstorms-cad/vcc.html)): 모니터 슬라이드쇼(Level 1·2, 15장 × 6초, 씨앗 번호로 같은 파일) 동물 25종 인식 경기를 연습·채점 — 🤖 가상 팀(정확도·반응 시간·흔들림·출력 방식) 또는 📷 AI 카메라(브라우저 MobileNet v2 + 내 사진으로 가르치기, 시뮬레이션 카메라·실제 웹캠·ROI), 6초 창마다 화면 출력·음성 따로 공식 규칙대로 자동 채점(틀린 답 섞이면 0, 여러 번이면 50%), 채점표 CSV, 심판 화면 새 창. 기본 그림은 이모지 클립아트(공식 대회 이미지 없음), 실제 사진은 폴더로 불러오기
- **자동 튜닝 학습**: JBC 루키 과제(R1~R12) 자동 채점, 경기장 16개(4×4)를 동시에 돌려 블록 프로그램의 숫자(거리·각도 등)를 자동으로 찾기, 실제 오차 반영 옵션, 최적값을 블록에 바로 적용
- **블록 자동 생성 학습**: 코드 없이 시작해 컴퓨터가 회전·이동·대기 블록을 스스로 조합해 보며 점수가 가장 높은 프로그램을 찾고, 결과를 SPIKE 블록으로 만들어 줌 (한 세대 48개 시도, 단계를 하나씩 늘려 가며 탐색)
- **물리엔진 학습**: 경기장마다 Rapier 물리 세계를 따로 만들어 무게·마찰·미끄러짐·캔 넘어짐까지 계산하며 학습 (2D로 먼저 학습 → 물리엔진 숫자 튜닝으로 다듬기 추천)
- **라인트레이싱 학습**: 라인 매트·RoboRAVE ES/MS/HS·직접 올린 매트에서 컬러 센서로 따라간 선의 비율로 채점, "무한 반복: 조향 = (반사광 − 목표값) × 비례값" 프로그램의 속도·목표값·비례값을 자동으로 찾아 블록으로 만들어 줌 (직접 짠 라인트레이싱 프로그램의 숫자 튜닝도 가능)
- **제어 방식 4가지**: 온오프 · P · PD · PID 제어를 초등학생 눈높이 설명과 함께 골라 학습, "4가지 모두 비교"로 점수·완주 시간 비교표 (PD·PID는 변수 블록 오차·이전 오차·누적 오차 사용)
- **실제 허브에서 실행 (Pybricks)**: 시뮬레이터의 워드블록을 Pybricks 파이썬으로 바꿔 웹 블루투스로 SPIKE Prime·Essential·Robot Inventor 허브에 내려보내 바로 실행, 허브의 출력 메시지 표시, 파이썬 코드 보기·복사·.py 저장 (허브에 Pybricks 펌웨어 필요, PC·안드로이드의 Chrome·Edge)
- **AI 카메라**: PC 카메라로 몸 스켈레톤(관절 위치·팔 각도·몸 기울기), 손 제스처·펼친 손가락 수, 얼굴, 물체(사람·공·컵 등 18종), 색 덩어리(빨강·초록·파랑·노랑)를 인식하고, 카메라로 직접 학습시키는 분류(클래스 4개)까지 "AI 카메라" 블록으로 써서 로봇을 움직이기. 시뮬레이터와 실제 Pybricks 허브(블루투스로 값 전송) 모두 동작, 브라우저 안에서만 처리(영상은 밖으로 나가지 않음)
- **워드블럭 블록**: 시뮬레이터 블록은 [로보메이커스 워드블럭](https://daewonlee81-glitch.github.io/Robomakers_APP/)과 같은 구성(시작·모터·주행·센서·허브·제어·연산·변수·내 블록·AI 카메라·게임패드·허스키렌즈·ESP32)과 같은 파이썬 코드·허브 라이브러리를 씁니다. 블루투스·USB 연결, ▶ 실행과 📥 허브에 다운로드(저장만 하고 허브 버튼으로 실행)
- 채점은 2025 JBC 중국 결선 루키 과제 규칙 기준 (캔이 원을 벗어나거나 넘어지면 실패, 로봇 전체 출발선 복귀, 차고 1초 정지, R7 큰 번호부터, 끝날 때 캔 접촉 금지, 매트 이탈 실패)
- 한국어 / English / 日本語 / 中文 / Español

## 실행
- 웹: GitHub Pages 주소로 접속
- 오프라인: 저장소를 내려받아 `index.html`을 더블클릭 (인터넷 불필요)

## 제작 · 문의
RoboMakers · Daewon Lee · robot-league@naver.com
오류 제보 시 프로그램 오른쪽 위 **RoboMakers** 버튼 → "환경 정보 복사" 내용을 함께 보내주세요.

## 사용한 데이터와 라이선스
- 부품 형상: [LDraw.org Parts Library](https://www.ldraw.org) — CC BY 4.0 (각 부품 작성자 표기 포함)
- Geekservo · CADA · Circuit Cubes 부품: Philippe Hurbain ([philohome.com](https://philohome.com)) — CC BY 4.0 / CCAL 2.0
- ESP32 · Arduino 보드: RoboMakers 단순화 모델 — CC BY 4.0
- 3D 엔진: [three.js](https://threejs.org) — MIT · ZIP: [JSZip](https://stuk.github.io/jszip/) — MIT · 블록 편집기: [Blockly](https://github.com/google/blockly) — Apache 2.0 · 물리엔진: [Rapier](https://rapier.rs) — Apache 2.0 · 파이썬 컴파일러: [Pybricks mpy-cross](https://github.com/pybricks/pybricks-micropython) — MIT · 허브 라이브러리: 로보메이커스 워드블럭 hublib (pupremote_hub·bluepad: [Anton's Mindstorms](https://github.com/antonvh) — GPL-3.0) · AI 카메라: [MediaPipe Tasks Vision](https://github.com/google-ai-edge/mediapipe)과 모델(포즈·제스처·얼굴·물체·이미지 임베딩) — Apache 2.0
- 세트 구성 정보: [Rebrickable](https://rebrickable.com)

LEGO®, MINDSTORMS®, SPIKE™는 LEGO Group의 상표이며, 이 프로젝트는 LEGO Group의 후원이나 승인을 받지 않았습니다.

## 워드블럭 에디터 연동 (wordblock-sync.js)

[로보메이커스 워드블럭 에디터](https://daewonlee81-glitch.github.io/Robomakers_APP/)의 새 블록(사물 인식·사물 학습·색 인식·색 학습, ESP32 핀·서보·네오픽셀)과 최신 허브 라이브러리를 `wordblock-sync.js` 가 시뮬레이터에 붙입니다.

- 에디터의 **🧪 시뮬레이터** 버튼 → 블록을 들고 이 시뮬레이터로 옵니다 (`?from=wordblock`).
- 시뮬레이터의 **✏️ 워드블럭 에디터로** 버튼 → 블록을 에디터로 돌려보냅니다.
- `wordblock-sync.js` 는 에디터 저장소의 `tools/sync_cad.py` 가 만듭니다. 직접 고치지 마세요.
- `app.js` 에는 훅 네 곳만 들어 있습니다 (`window.__wb` 확장, `window.__wbKeys`, `window.__wbFrames`, `window.__wbTb`). app.js 를 다시 빌드하면 이 훅을 다시 넣어야 합니다.

## UMC 경기장 (umc.js)

`umc.js` 가 로봇 시뮬레이터의 경기장 목록에 "UMC 미지 미션 챌린지" 묶음(미션 5종 × 주니어·시니어)을 붙입니다.

- 배치(바코드 값, 가로선 위치, 컵 위치와 색 카드, 도형, 상자 거리)는 경기장을 고를 때와 🎲 새 배치를 누를 때 새로 뽑습니다.
- UMC 5종과 Robofest 게임은 모두 같은 182×75cm 테이블(바닥보다 4.5cm 높음)을 씁니다. 로봇이나 물체가 테이블 밖으로 나가면 떨어집니다. 미션 3(컵 밀기)은 컵을 테이블 밖으로 떨어뜨리면 제거입니다.
- 📖 단계별 설명: 점수판 자리에 경기장 · 미지 요소 · 과제 · 채점 · 풀이 순서(게임은 과제 #1~#8)를 한 단계씩 보여 주고, 그 단계가 가리키는 곳을 경기장에 노랗게 표시합니다. 설명 중에는 프로그램이 멈추고 배치는 그대로입니다.
- 점수판은 운영 매뉴얼의 채점표를 따릅니다. 삐 소리 횟수와 화면 숫자는 `삐 소리`·`화면에 숫자 보여주기` 블록 호출로 판정합니다.
- 시뮬레이터에서는 출발 구역을 파란 선으로 그립니다(컬러 센서가 검은 선으로 읽지 않도록). 미션 5의 상자는 움직이지 않는 벽입니다.
- 같은 파일이 "Robofest 2027 게임 · RoboPetCare" 묶음(주니어·시니어)도 붙입니다. 치수는 Robofest Game Rules 2027 V3 의 3.2 Field Specifications 를 따랐습니다. 시뮬레이터는 물체를 밀어서 옮기는 2D 근사라서, 사료는 디스펜서 자리 밖으로 밀어내면 "꺼냄", 그릇 원 안으로 밀어 넣으면 "그릇 안"으로 채점하고, 너트는 3cm 넘게 움직이면 빠진 것으로 봅니다. 펫토이·디스펜서 손상 감점과 리셋 감점은 없습니다.
- 예제 프로그램은 `classes/UMC 예제/` 에 있습니다. 로봇 모델 없이 기본 로봇(모터 A·B, 컬러 C, 거리 D)으로 동작합니다.
- `app.js` 에는 훅 한 곳(`window.__umc`)만 들어 있습니다. app.js 를 다시 빌드하면 `window.__wb={` 바로 앞에 아래 한 줄을 다시 넣어야 합니다.

```js
window.__umc={mats:uo,api:Wn,T:T,esc:ce,i18n:pr,pose:()=>Te,props:()=>Xe,time:()=>vt,hub:()=>We,sim:()=>q,robot:()=>Q,mat:()=>Nt,cam:()=>wi,ctl:()=>Mi};
```

빌드할 때마다 줄인 변수 이름(`uo`, `Wn` 등)이 바뀔 수 있습니다. 순서대로 경기장 표, 시뮬레이터 API, 번역 함수, HTML 이스케이프, 번역 표, 로봇 위치, 물체 목록, 시뮬레이션 시간, 허브 화면 상태, 시뮬레이터 상태, 로봇, 현재 경기장, 카메라, 카메라 조작(OrbitControls)입니다.

자동 학습(경기 조건): UMC·Robofest 경기장에서 "학습"을 열면 16개 경기장마다 배치를 무작위로 새로 놓고(바닥 그림·벽·물체·출발 방향·삐 소리·화면 숫자를 경기장마다 따로), 점수판과 같은 채점표 점수(주니어·시니어, 2분)로 숫자를 튜닝합니다. 가장 좋은 프로그램의 점수는 매 세대 새 배치에서 다시 돌린 점수의 평균이라 운 좋은 배치 하나로 뽑히지 않습니다. 이를 위해 `app.js` 에 `window.__trx` 훅이 여러 곳 들어 있습니다. app.js 를 다시 빌드한 뒤에는 `python3 tools/patch_trx.py app.js` 로 다시 넣으세요 (줄인 변수 이름이 바뀌면 스크립트의 패턴도 맞춰야 합니다).

학습 모델 (trainmodel.js): 학습 창에서 ⚡ 언덕 오르기 · ⭐ 교차 엔트로피(추천, 원래 방식) · 🧬 유전 알고리즘 · 🧠 신경망(뉴로에볼루션) 중 하나를 고릅니다. 신경망은 로봇의 컬러·거리 센서를 입력으로, 숨은 층 6개, 출력 속도·회전의 작은 신경망 가중치를 학습하고, "최적값 적용"으로 「🧠 신경망으로 주행」 블록을 만듭니다 (시뮬레이터와 Pybricks 파이썬 모두). app.js 쪽 연결은 `window.__trs` 훅이며 `tools/patch_trx.py` 가 함께 넣습니다.

수업 도면 열기: 📥 수업 도면의 "내 로봇 모형 유지"를 켜면 지금 열린 로봇은 그대로 두고 도면의 블록 프로그램과 경기장만 가져옵니다(로봇만 들어 있는 도면은 그대로 엽니다). 프로그램이 쓰는 센서 포트가 내 로봇에 없으면 경고합니다.

화면 끌기: "위에서" 시점은 왼쪽 버튼(한 손가락)으로 끌어 화면을 옮깁니다. "비스듬히" 시점은 Shift+끌기, 오른쪽 버튼 끌기, 두 손가락 끌기로 옮깁니다. UMC·Robofest 경기장을 고르면 점수판에 가리지 않도록 화면이 자동으로 내려갑니다.

## 자동 테스트

`python tests/run.py` — 고친 뒤 다른 기능이 깨지지 않았는지 화면 없는 Chrome 으로 확인합니다 (자세한 내용은 [tests/README.md](tests/README.md)). 코드 구조와 고칠 때의 규칙은 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). GitHub 에 올리면 Actions 에서 저절로 돌아갑니다.


## 저사양 기기 최적화

- `perf.js` + `tools/patch_perf.py`(app.js 에 연결):
  - 부품 팔레트 그림은 미리 만든 `thumbs.json`(EV3 Core · SPIKE Prime · SPIKE Essential 세트, WebP) → 이 브라우저에 저장한 그림(IndexedDB) → 없을 때만 새로 그림. 화면에 보이는 칸부터 그림.
    (예전에는 열 때마다 87개를 새로 그려 빠른 PC 에서도 30초쯤 바빴고, 큰 부품 하나 때문에 15초 동안 화면이 멈춤)
  - 3D 화면: 2초 동안 입력이 없고 로봇·프로그램이 움직이지 않으면 1초에 4번만 그림. 입력이 오면 바로 원래대로.
  - 가벼운 모드(`rm.lite`, 워드블럭 에디터와 같은 설정 · `?lite=1` / `?lite=0`): 해상도 배율 1, 안티에일리어싱 끔.
- 부품 목록 · 색이 바뀌면 `python3 tools/build_thumbs.py http://127.0.0.1:8124/mindstorms-cad/index.html` 로 `thumbs.json` 을 다시 만듦 (그리는 방법이 바뀌면 `perf.js` 의 `VER` 도 올림).
- 시험: `python3 tests/run.py -k low-end-idle,app-hooks-patched`
