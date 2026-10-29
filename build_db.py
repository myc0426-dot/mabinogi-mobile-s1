import json, sys
sys.path.insert(0, '.')
from runes_wae import *
from runes_acc import NEW, OLD, DARK

S = {
 "inv_rune": ("Inven 符文資料庫(시즌 1 篩選)","https://mabimo.inven.co.kr/db/rune","2026-10 存取"),
 "inv_skill": ("Inven 攻略板:직업별 신규 스킬 모음","https://www.inven.co.kr/board/mabimo/6366/582","2025-09-25"),
 "inv_patch": ("Inven 攻略板:시즌 1 업데이트 패치 노트 요약","https://www.inven.co.kr/board/mabimo/6366/577","2025-09-24"),
 "inv_proc": ("Inven 攻略板:5레벨 가공 시설 제작 리스트","https://www.inven.co.kr/board/mabimo/6366/588","2025-09-30"),
 "inv_trade": ("Inven 攻略板:이멘 마하 NPC 물물 교환 리스트","https://www.inven.co.kr/board/mabimo/6366/583","2025-09-26"),
 "inv_trans": ("Inven 攻略板:초월 각인 방법 및 재료","https://www.inven.co.kr/board/mabimo/6366/606","2025-11-13"),
 "inv_cos": ("Inven 攻略板:신규 전설 의상 및 시즌, 패키지 의상들 모음","https://www.inven.co.kr/board/mabimo/6366/575","2025-09-24"),
 "inv_wcraft": ("Inven 攻略板:「무기 제작」 총정리(S0 基準)","https://www.inven.co.kr/board/mabimo/6366/130","2025-04-20"),
 "blog_lohol": ("tistory loholynight:팔라딘 변신/룬/인챈트/생활 정리","https://loholynight.tistory.com/101","2025-09-27"),
 "blog_master": ("tistory angelling:클래스 마스터 엠블럼 정리","https://angelling.tistory.com/464133","2025-10-21"),
 "namu_trans": ("namu.moe 鏡像:마비노기 모바일/변신","https://namu.moe/w/%EB%A7%88%EB%B9%84%EB%85%B8%EA%B8%B0%20%EB%AA%A8%EB%B0%94%EC%9D%BC/%EB%B3%80%EC%8B%A0","2026-10 存取"),
 "nippon_pal": ("nipponhashi:S0→S1 팔라딘 준비 가이드","https://mabinogimobile.nipponhashi.com/ko/guides/s0-to-s1-paladin-prep/","2026-10 存取"),
 "thewiki_dg": ("thewiki:마비노기 모바일/던전(페카·페론 고분)","https://thewiki.kr/w/%EB%A7%88%EB%B9%84%EB%85%B8%EA%B8%B0%20%EB%AA%A8%EB%B0%94%EC%9D%BC%2F%EB%8D%98%EC%A0%84","2026-10 存取"),
 "vortex": ("Vortex Gaming:시즌1 은동전 사용법(던전 vs 사냥터 보상)","https://vortexgaming.io/postdetail/561744","2025-10"),
 "gametoc": ("게임톡:S1 룬 규격·획득처","https://www.gametoc.co.kr/news/articleView.html?idxno=102078","2025-09"),
 "mabiwiki_sen": ("mabiwiki(日文攻略):センマイ平原","https://www.mabiwiki.com/regions/senmag-plain","2026-10 存取"),
}
items = []
def add(**k):
    k.setdefault("cls", ["全職業"]); k.setdefault("unconfirmed", []); k.setdefault("img", None)
    k["id"] = f"{k['tab']}-{len(items)}"
    items.append(k)

OBT_LEG = "룬 승급(升級)、페카/페론 고분、센마이 평원 사냥터、바리 어비스 等 S1 新內容掉落;★7 史詩升級失敗獲得「미지의 룬 조각」,集 100 個換未持有的 ★8 傳說符文。"
OBT_MYTH = "僅能直接掉落(不可升級取得),主要來源為「미스틱 던전」(需미스틱 던전 차원 열쇠),深層地城/獵場亦有低機率。"
IMG_RUNE = "https://upload3.inven.co.kr/upload/2025/09/24/bbs/i1503293939.png"
for ko, zh in WEAPON_MYTH: add(tab="rune", name=ko, slot="武器", type="神話", grade="★8 神話", effect=zh, obtain=OBT_MYTH, src=["inv_rune","inv_patch","gametoc"])
for ko, zh in WEAPON_LEG: add(tab="rune", name=ko, slot="武器", type="傳說", grade="★8 傳說", effect=zh, obtain=OBT_LEG, src=["inv_rune","gametoc"])
for ko, zh in ARMOR_MYTH: add(tab="rune", name=ko, slot="防具", type="神話", grade="★8 神話", effect=zh, obtain=OBT_MYTH, src=["inv_rune","inv_patch"])
for ko, zh in ARMOR_LEG: add(tab="rune", name=ko, slot="防具", type="傳說", grade="★8 傳說", effect=zh, obtain=OBT_LEG, src=["inv_rune","gametoc"])
for ko, zh in EMBLEM: add(tab="rune", name=ko, slot="紋章", type="傳說", grade="★8 傳說", effect=zh, obtain=OBT_LEG+" 菁英紋章僅地城掉落(獵場不掉)。", src=["inv_rune","vortex","gametoc"])
for c, lst in NEW.items():
    for ko, zh in lst: add(tab="rune", name=ko, cls=[c], slot="飾品", type="技能符文(新效果)", grade="★8 傳說", effect=zh, obtain=OBT_LEG, src=["inv_skill","inv_rune"])
for c, lst in OLD.items():
    for ko in lst: add(tab="rune", name=ko, cls=[c], slot="飾品", type="技能符文(既有效果 S1 版)", grade="★8 傳說", effect="既有技能符文效果的 S1 ★8 版本。中文效果整理中,請點來源看 Inven 原文。", obtain=OBT_LEG, src=["inv_rune"], unconfirmed=["效果數值(本站未整理)","新/舊分類為依官方「每職業 8 種=既有 6+新 2」推定"])
for ko in DARK: add(tab="rune", name=ko, cls=["暗黑術士"], slot="飾品", type="技能符文", grade="★8 傳說", effect="暗黑術士(S1 期間新增職業)專屬飾品符文。效果文本站未整理,請見來源。", obtain=OBT_LEG, src=["inv_rune"], unconfirmed=["效果數值","暗黑術士實裝日期"])

# ---- 裝備 / 強化道具 ----
G = "gear"
for n,s,a,b in [("인챈트 스크롤: 덩굴","防具","攻擊力 +170","暴擊 +40"),("인챈트 스크롤: 돌풍","防具","攻擊力 +170","終極技 +40"),("인챈트 스크롤: 올빼미","防具","攻擊力 +170","快速技能 +40"),("인챈트 스크롤: 폭스헌터","飾品","攻擊力 +1.5%","技能威力 +40"),("인챈트 스크롤: 회복","飾品","攻擊力 +1.5%","回復力 +40"),("인챈트 스크롤: 루비","飾品","攻擊力 +1.5%","傷害減少 +40"),("인챈트 스크롤: 몰아침","紋章","攻擊力 +170","連打傷害 +1%"),("인챈트 스크롤: 분쇄","紋章","攻擊力 +170","強打傷害 +1%"),("인챈트 스크롤: 확산","紋章","攻擊力 +170","多段傷害 +1%")]:
    add(tab=G, name=n, slot=s, type="新附魔", grade="S1", effect=f"基本:{a}、{b}。另隨機 0~2 個額外效果(五維 12~17;破防/減傷/強打/快攻/連擊/連打/技能威力/快速技能/範圍/急所迴避/暴擊/追加打/回復/終極技 17~22;追加 HP 62~67)。可再做「附魔增幅」:攻擊 +170→+187→+204 / +1.5%→+1.6%→+1.7%。", obtain="S1 地城與獵場掉落「新附魔完成品」與「新附魔碎片」。", src=["blog_lohol","inv_patch","vortex"], unconfirmed=["各附魔的具體掉落地點"])
add(tab=G, name="푸른 달의 인장(藍月印章)", slot="全部位", type="印章", grade="S1", effect="可用在已上「星之印章」的欄位,覆蓋原效果,且可在同一欄位再追加一次(最多改 2 種能力)。武器 攻擊 +500(另隨機:力/幸、力/意、巧/幸、巧/意、智/幸、智/意 各 +25~30);紋章 攻擊 +11%;項鍊 攻擊 +250;帽/衣/褲/手/鞋 防禦 +180;戒指 防禦 +80。", obtain="S1 地城與獵場掉落。", src=["blog_lohol","inv_patch","vortex"])
add(tab=G, name="클래스 마스터 엠블럼(職業大師紋章)", slot="紋章", type="紋章", grade="S1", effect="強化各職業核心被動為「+」版。例:大劍戰士「猛攻+」(觸發率大增、復仇額外疊層);樂師「永恆旋律+」(Moderato 期間全技能冷卻 -2 秒);劍術士使用秘劍時獲得暴擊/強打/連打增傷並提升層數與持續時間。需用「性能注入」把舊紋章的符文/刻印轉移過來。", obtain="角色 Lv85+任一職業 Lv65 → 完成「도약의 증표」任務得 職業大師獎章 5 個 → 向伊曼馬哈 NPC 아이던 購買;同職業再次購買 0 獎章。", src=["blog_master","inv_patch","blog_lohol"], unconfirmed=["多數職業的具體效果數值"])
add(tab=G, name="에픽 보석 / 스타프리즘 상위", slot="寶石", type="寶石", grade="史詩", effect="新增史詩稀有度寶石(星稜鏡上位);헬리오도르/그린 헬리오도르 可用 루벨라이트 合成成長(루벨라이트:全能力 +22、最大 HP +180)。", obtain="寶石合成;루벨라이트 含於付費 토탈 패키지。", src=["inv_patch","blog_lohol"], unconfirmed=["史詩寶石各項數值"])
add(tab=G, name="75~85 等裝備(武器/防具/飾品)", slot="全部位", type="可製作裝備", grade="Lv75~85", effect="製作台 Lv5 新增穿戴等級 75~85 的武器、防具、飾品;另有地城掉落的「눈이 각인된(刻眼)」武器/防具/飾品。", obtain="武器/防具/多用途製作台 Lv5 製作;페론 고분 等地城掉落。", src=["blog_lohol","vortex"], unconfirmed=["個別裝備名稱、攻擊力與配方材料"])
add(tab=G, name="룬 기억 / 룬 워드 / 기억 각인", slot="系統", type="符文系統", grade="★8", effect="取得已鑑定的 ★8 傳說/神話符文(或刻有它的裝備)時自動登錄「記憶中的符文」;集滿組合可啟動「符文字(Rune Word)」效果,最多選 5 種;「記憶刻印」可把記憶中的傳說符文刻到已有傳說符文的裝備上(不消耗符文,只替換唯一效果與名稱)。", obtain="系統功能。", src=["blog_lohol"])
add(tab=G, name="초월 각인(超越刻印)", slot="武器/防具/飾品", type="符文強化", grade="★8→超越", effect="把 ★8 傳說符文再升級。需先在 반호르 NPC 아이데른 完成任務,且只能在他那裡刻印。材料見「製作」分頁的 룬새김/룬결속 裝飾。", obtain="2025-11-13 更新(S1 後續)。", src=["inv_trans"])

# ---- 製作 ----
C = "craft"
def rec(name, facility, mats, time=None, out=None, src=("inv_proc",), note=None, unc=()):
    eff = "材料:" + "、".join(mats)
    if out: eff = f"產出 {out}。" + eff
    if time: eff += f"。加工時間 {time}"
    if note: eff += "。" + note
    add(tab=C, name=name, slot=facility, type="加工" if "加工" in facility else "製作", grade="Lv5", effect=eff, obtain=facility, src=list(src), unconfirmed=list(unc))
rec("최상급 옷감+(最上級布料+)","衣料加工設施 Lv5",["최상급 옷감 ×5","최상급 양털+ ×20(新)","양털 ×20"],"5 小時",out="×3")
rec("최상급 목재+(最上級木材+)","木材加工設施 Lv5",["최상급 목재+ ×5(原文如此)","최상급 통나무+ ×20(新)","나무 진액 ×20"],"5 小時",out="×3")
rec("운철괴(隕鐵錠)","金屬加工設施 Lv5",["은합금괴 ×4","운철 광석 ×20(新)","석탄 ×20"],"5 小時",out="×3")
rec("최상급 가죽+(最上級皮革+)","皮革加工設施 Lv5",["최상급 가죽 ×5","최상급 생가죽+(新,數量未列)","타닌 가루 ×20"],"5 小時",out="×3",unc=["최상급 생가죽+ 所需數量"])
rec("진정초 가루(鎮靜草粉)","藥品加工設施 Lv5",["진정초 ×20(新)"],"30 分",out="×5")
rec("솔솔 버섯 포자(솔솔菇孢子)","藥品加工設施 Lv5",["솔솔 버섯 ×30(新)","종이 ×3"],"35 分",out="×15")
rec("솔솔 버섯 진액(솔솔菇精華)","藥品加工設施 Lv5",["솔솔 버섯 포자 ×10","새록 버섯 진액 ×10"],"2 小時",out="×5")
rec("봉인의 결정(封印結晶)","藥品加工設施 Lv5",["황혼잠자리 ×3(新)","마나 허브 ×10","점토 ×3"],"10 分")
rec("환영 가루(幻影粉)","藥品加工設施 Lv5",["벼락 맞은 나뭇가지 ×20(新)","나비잠자리 ×10(新)"],"30 分",out="×5")
rec("물에 불린 쌀(泡水米)","食材加工 Lv5",["쌀 ×30(新)","물이 든 병 ×1"],"10 分",out="×5")
rec("밥(白飯)","食材加工 Lv5",["물에 불린 쌀 ×8","물이 든 병 ×2"],"75 分",out="×3")
rec("말린 찻잎(乾茶葉)","食材加工 Lv5",["찻잎 ×30(新)"],"1 小時",out="×3")
rec("발효된 찻잎(發酵茶葉)","食材加工 Lv5",["말린 찻잎 ×5","옷감 ×1"],"2 小時",out="×3")
for part, subs in [("룬새김 장식(武器/項鍊/戒指 超越刻印用)",[("룬새김 금속판",["운철괴 ×9","마력 회로 ×5","분노의 파편 ×50","연금술 부스러기 ×165"]),("룬새김 원형 목재",["최상급 목재 ×9","마력 회로 ×5","분노의 파편 ×50","연금술 부스러기 ×165"]),("룬새김 마나 결정",["은합금괴 ×15","마력 기폭제 ×10","마력 회로 ×5","망각의 파편 ×50","변화의 핵 ×200"])]),
                   ("룬결속 장식(防具 超越刻印用)",[("룬결속 금속판",["운철괴 ×9","마력 회로 ×5","야성의 파편 ×50","연금술 부스러기 ×165"]),("룬결속 가죽끈",["최상급 가죽+ ×9","마력 회로 ×5","야성의 파편 ×50","연금술 부스러기 ×165"]),("룬결속 매듭",["최상급 옷감 ×9","마력 회로 ×5","망각의 파편 ×50","변화의 핵 ×200"])])]:
    add(tab=C, name=part, slot="多用途製作台 Lv5", type="製作", grade="超越刻印", effect="由 3 個零件組成:" + ";".join(f"{n}({'、'.join(m)})" for n,m in subs), obtain="多用途製作台 Lv5;마력 회로 來自 타바르타스 레이드(2025-11 S1 後續)。", src=["inv_trans"], unconfirmed=["組合成「裝飾」本身的額外材料(原文只列 3 零件)","원문 「말겨 회로」疑為 마력 회로 錯字"])
for n,e in [("뛰어난 회복 물약S / 뛰어난 자동회복 물약S","藥品製作台 Lv5"),("최상급 붕대 / 내열·방한·절연·축복·봉인 붕대","藥品製作台 Lv5"),("섬세한 채집 도구 8종(伐木斧、十字鎬、藥草鋤、羊毛剪、鋤頭、鐮刀、捕蟲網、釣竿;Lv75)","多用途製作台 Lv5"),("흰 닭 / 갈색 닭 변신 인형(雞變身玩偶)","多用途製作台 Lv5"),("Lv75~85 武器 / 防具 / 飾品","武器/防具/多用途製作台 Lv5")]:
    add(tab=C, name=n, slot=e, type="製作", grade="Lv5", effect="S1 新增可製作品項。配方材料未在可取得的資料中列出。", obtain=e, src=["blog_lohol"], unconfirmed=["材料與數量"])
for n,a,b in [("카레라이스","力 +115","幸運 +115"),("미트 포트파이","力 +115","意志 +115"),("토마토 리조토","敏捷 +115","幸運 +115"),("호박 수프","敏捷 +115","意志 +115"),("녹차 크레이프 케이크","智力 +115","幸運 +115"),("호박 파이","智力 +115","意志 +115"),("금은 매운탕","全能力 +155","2 人以上在營火分食:10 分鐘內 攻擊/防禦 +170×隊員數"),("송어 파피요트","全能力 +155","2 人以上在營火分食:終極技量表全滿"),("옥수수차","意志 +1","生活經驗 +1%"),("녹차","意志 +3","生活經驗 +2%"),("홍차","意志 +5","生活經驗 +3%")]:
    add(tab=C, name=n, slot="料理", type="料理", grade="S1", effect=f"效果:{a};{b}", obtain="料理技能製作", src=["blog_lohol"], unconfirmed=["料理配方材料"])

# ---- 材料 ----
M="mat"
for n,src_,how in [("운철 광석(隕鐵礦石)","inv_proc","新採集物(採礦);用於隕鐵錠。센마이 평원 NPC 일레인 可以 100 個換 가죽+ ×3"),("최상급 양털+","inv_proc","新採集物(剪羊毛)"),("최상급 통나무+","inv_proc","新採集物(伐木);일레인 100 個換 단단한 통나무 ×3"),("최상급 생가죽+","inv_proc","新採集物(剝皮)"),("진정초","inv_proc","新藥草;德爾(델) 可用 파란 수국 ×10 交換 ×10"),("솔솔 버섯","inv_proc","新菇類採集物"),("황혼잠자리 / 나비잠자리","inv_proc","新昆蟲(捕蟲網)"),("벼락 맞은 나뭇가지","inv_proc","新採集物;用於幻影粉"),("쌀 / 찻잎","inv_proc","新農作物/茶樹採集"),("파란 수국","inv_trade","伊曼馬哈 採集物,可向 델 換 화살꽃/숨숨꽃/생채기꽃/진정초"),
 ("황금 사과 / 황금 우유 / 황금 네잎 클로버 / 황금 이끼 / 황금 부스러기 / 황금 줄기 / 황금 나뭇가지","inv_patch","S1 新增「黃金採集物」,可半無限採集(蘋果樹、乳牛、水井、藥草、礦石/鋤地、收割、茶樹/雷擊樹)"),
 ("증폭의 파편 / 거대한 증폭의 파편","vortex","附魔增幅材料;S1 地城與獵場掉落"),("미지의 룬 조각","blog_lohol","★7 史詩符文升級失敗或分解 ★8 時取得(同部位),100 個換 미지의 룬"),("심연의 마석 / 변이된 심연의 마석","inv_patch","新 바리 어비스 掉落的新資源"),("초월의 정수","inv_patch","미스틱 던전 報酬;★10 版本來自深層地城"),("빛의 흔적","nippon_pal","聖騎士等級(2026-02 開放至 Lv10)提升材料"),("마력 회로","inv_trans","타바르타스 레이드 掉落;超越刻印材料"),("미스틱 던전 차원 열쇠","vortex","進入미스틱 던전 用;低機率掉落、通行證等"),("거대한 룬의 파편","vortex","S1 地城/獵場掉落")]:
    add(tab=M, name=n, slot="材料", type="材料", grade="S1", effect=how, obtain=how, src=[src_])
for npc, t in [("델렌","호박 수프 ×2 → 최상급 가죽+ 或 최상급 목재+(各每日 2 次)"),("엘레노아","녹차 크레이프 케이크 ×2 → 최상급 옷감+(每日 2 次)"),("오슬라","카레라이스 ×1 → 철괴 ×5;카레라이스 ×2 → 운철괴 ×1(每日 2 次)"),("크레이그","금은 매운탕 ×1 → 最上級 耐熱/防寒/絕緣/祝福/封印 繃帶 ×3(帳號每日 1 次)"),("고든","쌀 ×30 → 밀가루 ×10(5 次);발효된 찻잎 ×10 → 묵직한 감자 ×5"),("도나","호박 파이 ×3 → 聖水 10 個箱"),("갈빈","분해된 장비 부품 ×1000 → 튼튼한 밧줄")]:
    add(tab=M, name=f"NPC 交換:{npc}", slot="以物易物", type="NPC 交換", grade="伊曼馬哈", effect=t, obtain="伊曼馬哈 NPC,多數每日重置", src=["inv_trade"])

# ---- 技能(聖騎士) ----
K="skill"
add(tab=K, name="팔라딘 변신(聖騎士變身)", slot="變身", type="聖騎士", grade="S1", effect="全職業共通。20 秒內 攻擊 +5%、防禦 +10%、最大 HP +10%、每秒回復 5% HP;開始時有演出與短暫無敵。量表隨終極技量表一起上升,不能與終極技同時用。每個區域(團本/深淵每區)限用 1 次,坐營火可恢復。", obtain="主線「여신강림 3장:팔라딘」中「갈라진 선택」任務完成後解鎖", src=["inv_patch","blog_lohol","namu_trans"])
add(tab=K, name="팔라딘 변신 해제(解除變身)", slot="變身", type="聖騎士", grade="S1", effect="變身中終極技按鈕改為「解除變身」;20 秒到或手動解除時,對周圍敵人造成傷害並暈眩。", obtain="變身中自動可用", src=["inv_patch","blog_lohol"], unconfirmed=["傷害係數","暈眩秒數"])
for n,e in [("정의(正義)","常駐加到攻擊力,提升戰鬥力"),("질서(秩序)","常駐加到防禦力,提升戰鬥力"),("심판(審判)","僅變身中提升攻擊力"),("가호(加護)","僅變身中提升防禦力"),("신성력(神聖力)","提升 正義、審判"),("항마력(抗魔力)","提升 秩序、加護")]:
    add(tab=K, name=n, slot="聖騎士能力值", type="聖騎士", grade="S1", effect=e, obtain="解鎖變身後出現", src=["blog_lohol","namu_trans"])
add(tab=K, name="팔라딘 레벨 / 아티팩트", slot="成長", type="聖騎士", grade="S1 後續", effect="2026-02-12 聖騎士等級開放到 Lv10,用「빛의 흔적」提升。神器(아티팩트)共 5 色,最多裝 5 個。例:「분쇄」無防備傷害 +8%(追加 HP +781、正義 +133、秩序 +133);「수호」變身中受傷 -9%。", obtain="神器由 타바르타스 / 에이렐 레이드 取得", src=["namu_trans","nippon_pal"], unconfirmed=["全部神器列表與數值"])
add(tab=K, name="브레이크 익스텐드(破防延長)", slot="共通系統", type="戰鬥系統", grade="S1", effect="延長被破防目標的破防時間。分 打擊/暈眩/精神/魅惑/冰結/石化 6 種;每名角色對每個目標只套用一次,多人同時施加效果遞減。", obtain="全職業平衡更新", src=["inv_patch"])

# ---- 地城/掉落 ----
D="drop"
add(tab=D, name="페카 고분(佩卡古墳)", slot="센마이 평원", type="地城", grade="Lv65+", effect="推薦等級 1F 66/82/97、2F 67/83/97(普通/困難/非常困難);深層 1~2F 95。BOSS:1F 갈퀴 날개 → 되살아난 메탈 오거 → 데미리치;2F 그림리퍼 → 되살아난 보병대장 → 밴시。深層(2026-06 追加)掉落 ★5~★7 S2 符文(紋章除外)、★10 超越精華等 S2 超越刻印材料。", obtain="入場 Lv65", src=["thewiki_dg","inv_patch","mabiwiki_sen"], unconfirmed=["S1 當時普通層的完整掉落表"])
add(tab=D, name="페론 고분(佩倫古墳)", slot="센마이 평원", type="地城", grade="Lv68+", effect="推薦等級 1F 69/84/98、2F 73/85/98。BOSS:1F 방랑자 할로우 나이트 → 왕의 묘지기 → 되살아난 호위기사;2F 지휘관 할로우 나이트 → 되살아난 트롤 → 마스터리치。2F 3 區實測掉落:刻眼武器/防具/飾品、新附魔碎片 0~1、碎寶石 4~5 種、符文碎片約 10(最多 20)、增幅碎片約 5、符文刻印裝備、Mystic Dice;另可能出 神話符文裝備、藍月印章、巨大符文碎片、新附魔完成品、미스틱 차원 열쇠、菁英紋章。", obtain="入場 Lv68", src=["thewiki_dg","vortex","inv_patch"], unconfirmed=["各物品掉落率"])
add(tab=D, name="센마이 평원 사냥터(森麥平原獵場)", slot="센마이 평원", type="獵場", grade="S1", effect="調查任務最高難度報酬:約 55,000 金、刻眼飾品、增幅碎片、稀有紋章符文、各種生活材料;另可能出 神話符文裝備、藍月印章、巨大符文碎片、新附魔完成品、미스틱 차원 열쇠(獵場不出菁英紋章)。新野外 BOSS 토르모그(有擊殺稱號)。", obtain="位於 반호르 北方", src=["vortex","inv_patch","mabiwiki_sen"])
add(tab=D, name="바리 어비스(바리深淵):지하 대공동 / 혼돈의 신전 / 부활의 신단", slot="바리", type="深淵", grade="Lv85", effect="2025-10-02 開放。BOSS 마라크、베스키아、네베론。戰力門檻 入門 20,000 / 困難 30,000 / 非常困難 35,000,需達成時間挑戰才能進下一難度。掉落 3205 骰子、심연의 마석、변이된 심연의 마석,以及 S1 符文。", obtain="Lv85 + 前置任務(이비 찾기)", src=["inv_patch","gametoc"], unconfirmed=["各 BOSS 專屬掉落表","BOSS 名 베스키아、네베론(先前媒體報導,本次未再核對)"])
add(tab=D, name="미스틱 던전(神秘地城)", slot="—", type="單人地城", grade="S1", effect="單人擊殺 미스틱 골렘;報酬為刻有 ★2 高級~★8 神話 符文的裝備與 超越精華。神話符文主要來源。", obtain="僅能用 미스틱 던전 차원 열쇠 進入", src=["inv_patch"], unconfirmed=["神話掉率"])
add(tab=D, name="콜헨 북쪽/남쪽 폐허 심층", slot="콜헨", type="深層地城", grade="Lv80 / Lv85", effect="S1 新增深層地城。", obtain="入場 Lv80 / Lv85", src=["inv_patch"], unconfirmed=["掉落表"])
add(tab=D, name="바리 1광구 / 2광구 매우 어려움", slot="바리", type="地城難度", grade="Lv80 / Lv81", effect="新增「非常困難」難度。另 구름 황야 新增非常困難(Lv74);週間副本(黃金/觸媒/寶石)各加第 4 階。", obtain="—", src=["inv_patch"], unconfirmed=["掉落表"])

# ---- 時裝/坐騎 ----
F="fashion"
add(tab=F, name="S1 新傳說時裝 / 季節套裝 / 幸運箱時裝 2 種 / 冒險家高級通行證時裝", slot="時裝", type="時裝", grade="S1", effect="Inven 整理外觀圖(見來源)。時裝套裝效果上調:如 3 件 全能力 +90→+155、4~5 件 攻/防 +175→+310(高稀有度)。", obtain="付費抽、季節套裝、幸運箱、通行證", src=["inv_cos","inv_patch"], img="https://upload3.inven.co.kr/upload/2025/09/24/bbs/i1180234034.png", unconfirmed=["各時裝名稱與個別數值"])
add(tab=F, name="큰북(大鼓)", slot="樂器", type="樂器", grade="S1", effect="新樂器", obtain="NPC 네일 商店", src=["inv_patch","blog_lohol"])
add(tab=F, name="坐騎", slot="坐騎", type="坐騎", grade="—", effect="可取得的資料中沒有 S1 新坐騎。", obtain="—", src=["inv_patch"], unconfirmed=["是否有新坐騎"])

timeline = [
 ("2025-09-19","展示會公開 S1 新傳說符文與技能符文"),("2025-09-25","S1「팔라딘」改版:伊曼馬哈、森麥平原、佩卡/佩倫古墳、聖騎士變身、★8 符文、Lv85"),
 ("2025-10-02","新 바리 어비스 3 種開放"),("2025-11-13","타바르타스 團本與超越刻印"),("2026-02-12","聖騎士等級開放至 Lv10"),("2026-06-25","「빛과 어둠」更新:深層古墳(S2 符文)")]
data = {"generated":"2026-10-29","sources":{k:{"title":v[0],"url":v[1],"date":v[2]} for k,v in S.items()},"items":items,"timeline":[{"date":d,"text":t} for d,t in timeline]}
for it in items:
    for s in it["src"]: assert s in S, s
json.dump(data, open(sys.argv[1],"w",encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(items), Counter(i["tab"] for i in items))
