#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ATIO 開心農場網頁：v2.4 -> v2.6 更新（含 ESP32 模擬器 x 智慧農場遊戲區塊）
import os, re, shutil, sys, time
WEB = "/var/www/html"
SRC = os.path.join(WEB, "index.html")
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"v26_report.pptx": "ATIO_v2.6_report.pptx", "v26_sim_game.jpg": "sim_game.jpg", "v26_game_linked.jpg": "game_linked.jpg"}
REPS = [
[
"<a href=\"#v24\">v2.4 升級</a>",
"<a href=\"#emu\">模擬器 × 遊戲</a>\n      <a href=\"#v26\">v2.6 升級</a>",
1
],
[
"🌱 智慧農業監控系統 · v2.4",
"🌱 智慧農業監控系統 · v2.6",
1
],
[
"v2.4 改用類比讀值，反應更細膩，精準判斷補光時機。",
"類比讀值反應細膩，v2.6 以 150／300 lux 判斷補光時機。",
1
],
[
"量測水箱剩餘水量，水太少就鎖定水泵，避免空抽燒壞。",
"量測水箱剩餘水量並換算成百分比，低於 15% 就鎖定水泵，避免空抽燒壞。",
1
],
[
"模擬演示 · 邏輯與實機 v2.4 相同",
"模擬演示 · 邏輯與實機 v2.6 相同",
1
],
[
"<div class=\"hint\">&lt; 300 lux 開燈 · &gt; 500 lux 關燈 · 中間是緩衝區，不會閃爍開關</div>",
"<div class=\"hint\">&lt; 150 lux 開燈 · &gt; 300 lux 關燈 · 中間是緩衝區，不會閃爍開關</div>",
1
],
[
"<div class=\"hint\">≤ 35% 開始澆水 · 澆到 55% 才停止，避免頻繁啟停</div>",
"<div class=\"hint\">&lt; 30% 開始澆水 · 超過 60% 才停止，避免頻繁啟停</div>",
1
],
[
"<output id=\"oWater\">9.0 cm</output>",
"<output id=\"oWater\">60%</output>",
1
],
[
"<input type=\"range\" id=\"rWater\" min=\"0\" max=\"15\" value=\"9\" step=\"0.5\">",
"<input type=\"range\" id=\"rWater\" min=\"0\" max=\"100\" value=\"60\" step=\"1\">",
1
],
[
"<div class=\"hint\">&lt; 5 cm 自動鎖定水泵，保護馬達不空抽</div>",
"<div class=\"hint\">&lt; 15% 自動鎖定水泵，保護馬達不空抽</div>",
1
],
[
"== ATIO FARM v2.4 ==",
"== ATIO FARM v2.6 ==",
1
],
[
"<span id=\"oledWater\">9.0 cm</span>",
"<span id=\"oledWater\">60 %</span>",
1
],
[
"試試看：把光照拉到 300 以下、土壤拉到 35% 以下，再把水位拉到 5 cm 以下——看水泵如何被安全鎖定。",
"試試看：把光照拉到 150 以下、土壤拉到 30% 以下，再把水位拉到 15% 以下——看水泵如何被安全鎖定。",
1
],
[
"<span>光照 &lt; 300 lux 持續 3 秒</span>",
"<span>光照 &lt; 150 lux</span>",
1
],
[
"<span>光照 &gt; 500 lux</span>",
"<span>光照 &gt; 300 lux</span>",
1
],
[
"<span>300 – 500 lux 緩衝區</span>",
"<span>150 – 300 lux 緩衝區</span>",
1
],
[
"<span>土壤 ≤ 35%</span>",
"<span>土壤 &lt; 30%</span>",
1
],
[
"<span>土壤達 55%</span>",
"<span>土壤 &gt; 60%</span>",
1
],
[
"<span>水位 &lt; 5 cm</span>",
"<span>水位 &lt; 15%</span>",
1
],
[
"<div class=\"rule\"><span>水位連續 3 次 &lt; 3 cm</span><b class=\"act-bad\">發出警示</b></div>",
"<div class=\"rule\"><span>手動抽水滿 15 秒</span><b class=\"act-bad\">自動停止</b></div>",
1
],
[
"v2.4 改走 AWS 雲端 Broker 的 443 埠",
"自 v2.4 起改走 AWS 雲端 Broker 的 443 埠",
1
],
[
"<section id=\"v24\">",
"<section id=\"emu\">\n  <div class=\"wrap\">\n    <div class=\"sec-no\">06 — SIMULATOR × GAME</div>\n    <h2>沒有硬體也能跑：ESP32 模擬器 × 智慧農場遊戲</h2>\n    <p class=\"sec-lead\">v2.6 的同一份韌體，除了跑在實體 ESP32 上，也能在電腦上的 ESP32 模擬器執行。模擬器新增「農場遊戲」面板：遊戲每秒讀取模擬 ESP32 的狀態、按鈕送回控制指令，遊戲裡的日夜還會帶動虛擬感測器。實體裝置、模擬器與遊戲，用的是同一套 v2.6 規則。</p>\n    <div class=\"live-grid\">\n      <figure class=\"live-card reveal\">\n        <a class=\"light-bg\" href=\"v26/sim_game.jpg\" target=\"_blank\" rel=\"noopener\" aria-label=\"放大查看 ESP32 模擬器與農場遊戲面板\">\n          <img src=\"v26/sim_game.jpg\" alt=\"ESP32 模擬器畫面：左側是 SmartFarm v2.6 電路與虛擬元件，右側是農場遊戲面板\" loading=\"lazy\">\n        </a>\n        <figcaption class=\"live-cap\">\n          <span class=\"no\">畫面 01 · ESP32 模擬器</span>\n          <h3>🖥️ 左邊是電路，右邊是農場</h3>\n          <p>模擬器工具列新增「農場遊戲」按鈕，遊戲在右側面板執行。DHT11、TEMT6000、土壤感測器、水桶與 HC-SR04、繼電器、L9110 都是可調整的虛擬元件。</p>\n          <a class=\"zoom\" href=\"v26/sim_game.jpg\" target=\"_blank\" rel=\"noopener\">放大查看 ↗</a>\n        </figcaption>\n      </figure>\n      <figure class=\"live-card reveal\">\n        <a class=\"light-bg\" href=\"v26/game_linked.jpg\" target=\"_blank\" rel=\"noopener\" aria-label=\"放大查看遊戲已連動畫面\">\n          <img src=\"v26/game_linked.jpg\" alt=\"智慧農場遊戲控制台顯示已連動 ESP32 模擬器與即時讀值\" loading=\"lazy\">\n        </a>\n        <figcaption class=\"live-cap\">\n          <span class=\"no\">畫面 02 · 智慧農場遊戲</span>\n          <h3>🎮 遊戲顯示「● 已連動」</h3>\n          <p>連動後，遊戲裡的溫濕度、土壤、光照與水位都換成 ESP32 量到的數值，植物依這些數值生長；切換補光燈、水泵，模擬器上的元件也跟著動。</p>\n          <a class=\"zoom\" href=\"v26/game_linked.jpg\" target=\"_blank\" rel=\"noopener\">放大查看 ↗</a>\n        </figcaption>\n      </figure>\n    </div>\n    <div class=\"remote\" style=\"margin-top:18px\">\n      <div class=\"rcard\"><div class=\"k\">/api/status · 1s</div><h3>📥 即時讀值</h3><p>遊戲每秒讀取 ESP32 的狀態 JSON，溫濕度、土壤、光照、水位與燈泵狀態全部同步。</p></div>\n      <div class=\"rcard\"><div class=\"k\">/api/set</div><h3>🕹️ 反向控制</h3><p>遊戲裡的補光燈、水泵、轉速按鈕送到 ESP32 的 setCommand()，和網頁、MQTT 走同一套控制邏輯。</p></div>\n      <div class=\"rcard\"><div class=\"k\">/__sim/set · 3s</div><h3>🌗 日夜帶動感測器</h3><p>遊戲的日出日落寫進虛擬 DHT11 與 TEMT6000，ESP32 的自動補光（&lt; 150 lux 開、&gt; 300 lux 關）就跟著日夜運作。</p></div>\n      <div class=\"rcard\"><div class=\"k\">16 / 16</div><h3>✅ 連動測試通過</h3><p>讀值、燈泵控制、感測器帶動、自動澆水與存檔，連動自動測試全部通過。</p></div>\n    </div>\n    <div class=\"video-actions\" style=\"margin-top:18px\">\n      <a class=\"dl-btn\" href=\"https://cherish200466-ctrl.github.io/farm-game/\" target=\"_blank\" rel=\"noopener\">🌱 開啟智慧農場遊戲</a>\n      <a class=\"dl-btn ghost\" href=\"v26/ATIO_v2.6_report.pptx\" download=\"ATIO-farm-v2.6-report.pptx\">⬇ 下載 v2.6 完整報告（PPTX）</a>\n    </div>\n    <p class=\"video-note\">畫面為連動測試環境截圖。網路版遊戲可單獨遊玩；要和 ESP32 連動，請在電腦上的模擬器按「農場遊戲」開啟。</p>\n  </div>\n</section>\n\n<section id=\"v26\">",
1
],
[
"<div class=\"sec-no\">06 — VERSION 2.4</div>",
"<div class=\"sec-no\">07 — VERSION 2.6</div>",
1
],
[
"<h2>v2.4 升級了什麼？</h2>",
"<h2>v2.6 升級了什麼？</h2>",
1
],
[
"2026 年 12 月 10 日的 v2.4，是針對「量得更準、澆得更聰明、連得更穩」的一次全面進化。",
"v2.6 重新整理了自動規則、水位保護與狀態回報，同一份韌體同時跑在實體裝置、ESP32 模擬器與智慧農場遊戲上。下表比較 v2.4 與 v2.6。",
1
],
[
"<div class=\"vrow head\"><div>項目</div><div>之前</div><div>v2.4</div></div>",
"<div class=\"vrow head\"><div>項目</div><div>v2.4</div><div>v2.6</div></div>",
1
],
[
"<div class=\"vrow\"><div class=\"item\">光照感測</div><div>數位模組，僅粗略判斷亮暗</div><div class=\"new\">TEMT6000 類比讀值，接 GPIO35，lux 判斷更細膩</div></div>",
"<div class=\"vrow\"><div class=\"item\">補光門檻</div><div>&lt; 300 lux 開、&gt; 500 lux 關</div><div class=\"new\">&lt; 150 lux 開、&gt; 300 lux 關（TEMT6000 · GPIO35）</div></div>",
1
],
[
"<div class=\"vrow\"><div class=\"item\">溫濕度</div><div>舊款感測模組</div><div class=\"new\">DHT11，讀值穩定、接線單純</div></div>",
"<div class=\"vrow\"><div class=\"item\">澆水門檻</div><div>≤ 35% 開始、55% 停止</div><div class=\"new\">&lt; 30% 開始、&gt; 60% 停止，仍是抽 3 秒、停 20 秒</div></div>",
1
],
[
"<div class=\"vrow\"><div class=\"item\">水泵驅動</div><div>只有開 / 關兩種狀態</div><div class=\"new\">L9110 + PWM，低 / 中 / 高三段轉速</div></div>",
"<div class=\"vrow\"><div class=\"item\">水位保護</div><div>水位 &lt; 5 cm 鎖定水泵</div><div class=\"new\">水位換算成百分比，&lt; 15% 鎖定；手動抽水最長 15 秒</div></div>",
1
],
[
"<div class=\"vrow\"><div class=\"item\">澆水方式</div><div>連續抽水，容易過濕</div><div class=\"new\">脈衝式：抽 3 秒、停 20 秒，讓水慢慢滲透</div></div>",
"<div class=\"vrow\"><div class=\"item\">水泵轉速</div><div>L9110 + PWM 三段</div><div class=\"new\">低 60%／中 80%／高 100%，網頁、MQTT、遊戲都能切換</div></div>",
1
],
[
"<div class=\"vrow\"><div class=\"item\">MQTT 連線</div><div>一般 Broker 連線</div><div class=\"new\">AWS 雲端 Broker · 443 埠，新增 pump_speed 主題</div></div>",
"<div class=\"vrow\"><div class=\"item\">狀態回報</div><div>各項數值分開回報</div><div class=\"new\">farm/status/json 一次回報感測值、燈泵狀態與模式</div></div>\n      <div class=\"vrow\"><div class=\"item\">開發驗證</div><div>只能接實體硬體測試</div><div class=\"new\">同一份韌體可在 ESP32 模擬器執行，並與智慧農場遊戲連動測試</div></div>",
1
],
[
"<div class=\"sec-no\">07 — THE FILM</div>",
"<div class=\"sec-no\">08 — THE FILM</div>",
1
],
[
"<div class=\"sec-no\">08 — WHAT'S NEXT</div>",
"<div class=\"sec-no\">09 — WHAT'S NEXT</div>",
1
],
[
"水位連續 3 次低於 3 cm，系統立刻推播",
"水位連續 3 次低於 15%，系統立刻推播",
1
],
[
"觸發：&lt; 3 cm × 3 次",
"觸發：&lt; 15% × 3 次",
1
],
[
"智慧農業監控系統 v2.4<br>",
"智慧農業監控系統 v2.6<br>",
1
],
[
"water.toFixed(1)+' cm'",
"water+'%'",
2
],
[
"if(lux<300) lightOn=true; else if(lux>500) lightOn=false;",
"if(lux<150) lightOn=true; else if(lux>300) lightOn=false;",
1
],
[
"(lux<300?'太暗了，自動補光中'",
"(lux<150?'太暗了，自動補光中'",
1
],
[
"(lux>500?'光照充足'",
"(lux>300?'光照充足'",
1
],
[
"var locked = water<5;",
"var locked = water<15;",
1
],
[
"if(soil<=35) {",
"if(soil<30) {",
1
],
[
"else if(soil>=55) watering=false;",
"else if(soil>60) watering=false;",
1
],
[
"var pumpActive = watering && !locked && soil<55;",
"var pumpActive = watering && !locked && soil<=60;",
1
],
[
"'水位低於 5 cm，禁止抽水保護馬達'",
"'水位低於 15%，禁止抽水保護馬達'",
1
],
[
"'⚠️ 請先補水，水位回到 5 cm 以上才解除鎖定'",
"'⚠️ 請先補水，水位回到 15% 以上才解除鎖定'",
1
],
[
"soil>=55 ? '已澆透（≥55%），停止' : '土壤水分足夠（>35%）'",
"soil>60 ? '已澆透（>60%），停止' : '土壤水分足夠（≥30%）'",
1
],
[
"sunny:{l:850,s:48,w:9}, night:{l:120,s:48,w:9}, dry:{l:620,s:22,w:9}, empty:{l:620,s:22,w:2.5}",
"sunny:{l:850,s:48,w:60}, night:{l:120,s:48,w:60}, dry:{l:620,s:22,w:60}, empty:{l:620,s:22,w:8}",
1
]
]
PPTX_RE = "href=\"data:[^\"]*\" download=\"ATIO-farm-v2\\.4-presentation-20261215\\.pptx\">⬇ 下載 v2\\.4 專題簡報（PPTX）"
PPTX_NEW = "href=\"v26/ATIO_v2.6_report.pptx\" download=\"ATIO-farm-v2.6-report.pptx\">⬇ 下載 v2.6 完整報告（PPTX）"
for f in FILES:
    if not os.path.isfile(os.path.join(HERE, f)):
        sys.exit("找不到 %s，請先下載到同一個資料夾" % f)
s = open(SRC, encoding="utf-8").read()
if "== ATIO FARM v2.6 ==" in s:
    sys.exit("網頁已經是 v2.6，不需要再執行")
miss = []
for a, b, c in REPS:
    n = s.count(a)
    if n != c:
        miss.append((a[:40], n)); continue
    s = s.replace(a, b)
s, k = re.subn(PPTX_RE, PPTX_NEW, s, count=1)
if k != 1: miss.append(("pptx 下載按鈕", 0))
bak = SRC + ".bak_v24_" + time.strftime("%Y%m%d%H%M%S")
shutil.copy2(SRC, bak)
os.makedirs(os.path.join(WEB, "v26"), exist_ok=True)
for f, dst in FILES.items():
    p = os.path.join(WEB, "v26", dst); shutil.copy(os.path.join(HERE, f), p); os.chmod(p, 0o644)
open(SRC, "w", encoding="utf-8").write(s)
print("完成：已備份舊網頁到", bak)
print("套用 %d / %d 項修改" % (len(REPS) + 1 - len(miss), len(REPS) + 1))
for m in miss: print("  未套用：", m)
print("新網頁大小：%.1f MB" % (len(s.encode()) / 1e6))
