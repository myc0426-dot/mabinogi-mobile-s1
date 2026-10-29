# 瑪奇 Mobile 韓服 S1 新內容資料庫(繁中、純靜態)

這是給玩家搶先看的資料庫,收錄韓服 Season 1(聖騎士)新增的符文、裝備、製作品、材料、技能、地城掉落和時裝/坐騎。

## 開啟方式
```
python3 -m http.server 8765   # 打開 http://localhost:8765/
```
頁面用 fetch 讀取 data.json,所以不能直接用 file:// 開啟。

## 結構
- `index.html`、`css/style.css`、`js/app.js`:分成 7 個分頁,用卡片呈現。可搜尋名稱、效果與取得方式,也能依職業、部位、類型篩選,或只看含未確認欄位的項目。網址 hash 可直接連到指定分頁,例如 `#craft`。
- `data.json`:`{generated, sources, items[], timeline[]}`。每個 item 都有 `src`(來源 key)和 `unconfirmed`(未確認欄位)。
- `build_db.py`(以及 `runes_wae.py`、`runes_acc.py`):產生 data.json。執行方式:`python3 build_db.py data.json`。

## 原則
- 每筆資料都附來源。查不到的就標「未確認」,不自行推測。
- 中文譯名是非官方翻譯,韓文原名會保留。
- 圖片只放原站連結,不下載或轉存。
- 主要來源:Inven 마비노기 모바일 룬 DB 與攻略/情報板、namu.wiki、nipponhashi、粉絲部落格、媒體報導。完整清單見頁尾或 data.json。

## 翻譯(2026-10-29)
- 產生流程:`python3 build_db.py data.json && python3 translate.py`
- 名稱中文為主、`name_ko` 保留韓文原名;`ko_text` 保留原始韓文供搜尋(中韓文皆可搜)。
- `tr`:tw=台服官方譯名(對照 erinn.tw)、twlow=沿用台服同名低階符文、pc=沿用 PC 版台服譯名、tbd=社群(nipponhashi)或本站暫譯;pc/tbd 顯示「台版譯名未定」。
- `tr_note`:翻譯疑慮。參考資料存於 `ref/`。
