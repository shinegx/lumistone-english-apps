# RE2 Unit 4A 来源记录（2026-12-17）

## 课文
- Reading Explorer 2 第 3 版，Unit 4 *Traditions and Rituals*，Reading A "Living Treasures"，段落 A–G，小标题 E 前 "Protecting Cultural Roots"。
- 课文全文双源核对：
  1. TopWorksheets 交互练习页全文转录（A–G 完整，含脚注标记 UNESCO¹ / henna² / veil³）：https://www.topworksheets.com/en/english-language/reading-comprehension/living-treasures-69aa8087bafa9
  2. ShadowingEnglish 课文朗读逐句转写（37 个片段，含段落字母与小标题位置，与上源逐句一致；个别 ASR 误听如 tequion、Duvel、henna square designs 已按上源与 UNESCO 官方文件修正）：https://shadowingenglish.com/practice/reading-explorer-2-unit-4a-living-treasures-DFrmg2LYBGY
- 单元身份佐证：Ritsumeikan 大学教学大纲（RE2 第 3 版 ISBN 9780357116265，Unit 4 Traditions and Rituals / Reading 4A Living Treasures）；ELTNG 官方第三版新课文清单（Living Treasures = UNESCO 'living cultural heritage'）。
- Tlemcen 婚礼细节与 UNESCO 官方决定文件互证（金色丝裙、henna 图案、金色丝面纱、婚宴摘面纱）：https://ich.unesco.org/en/decisions/7.COM/11.1
- 不确定项：Puppet Theater/Theatre 拼写（转录作 Theater，英式书可能作 Theatre）；Taekkyeon 拼写（转录作 Taekkyeon，ASR 作 tequion）；Al Sadu 大小写；Cécile Duvelle 拼写（转录作 Duvelle）；脚注原文未取得，程序小注为自编释义并标注；照片说明未知，未收录。未取得纸质书逐字扫描，标点以转录源为准。

## 目标词（10）
ceremony, wrap, symbol, approve, wedding, site, diverse, craft, identity, promote。
依据：第 3 版答案册（Studocu）Unit 4A Vocabulary Practice 答案：A. ceremony / wrap / symbols / approves / wedding；B. site / diverse / crafts / identity / promote。课文形式 wrapped / approved / symbols / sites / crafts。

## Reading Skill
Using Context for Unfamiliar Vocabulary（用上下文猜生词）。依据：Ritsumeikan 教学大纲（Dealing with Unfamiliar Vocabulary (1) — Using Context）、elt365 scope-and-sequence（Unit 4: Using context for unfamiliar vocabulary; differentiating main ideas and supporting details，后者为 4B）。答案册技能题段落分布（cuisine Para D / martial art Para C / ritual Para E / roots Para G / veil Para E）佐证。程序技能题自编，未抄教材题。

## 练习题
全部自编，未复现教材练习。扫描/听力答案均可在课文中定位，build_app.py verify() 程序化校验。听力题为课文句音频 + 自编问题，选项打乱、音频播完才解锁、答完才出现下一题。

## 音频
Kokoro af_heart，句音频 32 + 段音频 7（p_a/p_b 整段生成，p_c–p_g 由句音频拼接）+ 生词 54 + 例句 20 + 标题/反馈 5 = 118 条，96 kbps，active-RMS 归一化 -20.5 dBFS（实测极差约 0.25 dB）。Whisper-small 逐条转写 118/118 通过（专名 ASR 变体已裁定：Taekkyeon/Tlemcen/Cécile Duvelle/Al Sadu/kimchi/henna；孤立词 veil/festival/martial/handicraft/regional/feast/root 用载体短语重录）。待耳检：Tlemcen、Taekkyeon、Duvelle 发音。年份读法 two thousand eight/ten/fifteen/seventeen，300 = three hundred。转写核对见 audio_verification.json。

## 来源链接
- TopWorksheets 全文：https://www.topworksheets.com/en/english-language/reading-comprehension/living-treasures-69aa8087bafa9
- ShadowingEnglish 转写：https://shadowingenglish.com/practice/reading-explorer-2-unit-4a-living-treasures-DFrmg2LYBGY
- Studocu RE2 第 3 版答案册：https://www.studocu.vn/vn/document/truong-dai-hoc-fpt/introduction-to-hospitality-management/738136223-reading-explorer-2-3rd-ed-answer-key-compress/124466928
- Ritsumeikan 教学大纲：https://ct.ritsumei.ac.jp/syllabuspage/db/1c/93/00_pc_ja.html
- ELTNG 第三版清单：https://www.eltngl.com/assets/downloads/rex3e_pro0000009087/rex_whatsnew.pdf
- UNESCO Tlemcen 决定：https://ich.unesco.org/en/decisions/7.COM/11.1
