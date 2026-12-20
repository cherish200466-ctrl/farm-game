#!/usr/bin/env python3
# 安裝「ESP32 模擬器 × 智慧農場遊戲」網頁展示版到 /var/www/html/v26/demo/，並在首頁加入口按鈕。
# 用法：sudo python3 v26_demo_install.py   （v26_demo.zip 放在同一個資料夾）
import hashlib, os, shutil, sys, time, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
WEB = '/var/www/html'
DEST = os.path.join(WEB, 'v26', 'demo')
WASM_URL = 'https://cherish200466-ctrl.github.io/farm-game/index.wasm'
WASM_SHA = '7eda98958eb09135a1acb54a4323a00b1a55af1997f15fa1cdc2b93e3df46656'

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

os.makedirs(DEST, exist_ok=True)
with zipfile.ZipFile(os.path.join(HERE, 'v26_demo.zip')) as z:
    z.extractall(DEST)
print('1. 已解壓展示版到', DEST)

wasm = os.path.join(DEST, 'game', 'index.wasm')
if not (os.path.exists(wasm) and sha(wasm) == WASM_SHA):
    print('2. 下載遊戲引擎 index.wasm（約 38 MB）…')
    urllib.request.urlretrieve(WASM_URL, wasm + '.part')
    if sha(wasm + '.part') != WASM_SHA:
        sys.exit('   ✗ index.wasm 檢查碼不符，停止安裝')
    os.replace(wasm + '.part', wasm)
print('2. index.wasm 檢查碼正確')

for root, dirs, files in os.walk(os.path.join(WEB, 'v26')):
    for d in dirs: os.chmod(os.path.join(root, d), 0o755)
    for f in files: os.chmod(os.path.join(root, f), 0o644)

idx = os.path.join(WEB, 'index.html')
s = open(idx, encoding='utf-8').read()
MARK = 'href="v26/demo/"'
if MARK in s:
    print('3. 首頁已經有展示版按鈕，略過')
else:
    old_btn = '<a class="dl-btn" href="https://cherish200466-ctrl.github.io/farm-game/" target="_blank" rel="noopener">🌱 開啟智慧農場遊戲</a>'
    new_btn = ('<a class="dl-btn" href="v26/demo/" target="_blank" rel="noopener">🧪 線上試玩：模擬器 × 遊戲</a>\n      '
               '<a class="dl-btn ghost" href="https://cherish200466-ctrl.github.io/farm-game/" target="_blank" rel="noopener">🌱 只玩遊戲</a>')
    old_note = '網路版遊戲可單獨遊玩；要和 ESP32 連動，請在電腦上的模擬器按「農場遊戲」開啟。'
    new_note = '「線上試玩」是網頁展示版：用 JavaScript 照 v2.6 規則模擬 ESP32，打開就能和遊戲連動，不用安裝；要跑真正的韌體，請在電腦上的模擬器按「農場遊戲」開啟。'
    n1, n2 = s.count(old_btn), s.count(old_note)
    if n1 != 1:
        sys.exit('   ✗ 找不到首頁的遊戲按鈕（%d 處），首頁沒有修改' % n1)
    shutil.copy2(idx, idx + '.bak_demo_' + time.strftime('%Y%m%d%H%M%S'))
    s = s.replace(old_btn, new_btn)
    if n2 == 1: s = s.replace(old_note, new_note)
    open(idx, 'w', encoding='utf-8').write(s)
    print('3. 首頁已加入「線上試玩：模擬器 × 遊戲」按鈕（說明文字 %s）' % ('已更新' if n2 == 1 else '未找到，保留原樣'))
print('完成：http://<網站>/v26/demo/')
