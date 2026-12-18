# RE2 Unit 4B 来源记录（2026-12-18）

## 课文
- Reading Explorer 2 第 3 版，Unit 4 *Traditions and Rituals*，Reading B "The Changing Face of Kung Fu"，段落 A–E（28 句）。
- **课文为多源重构文本，不宣称逐字原文**：段落与句子由父级任务 brief 提供（多源重构），未取得纸质书逐字扫描核对。标点、大小写（如 Master Hu Zhengsheng、Dengfeng、Shaolin Temple）、数字写法（16 centuries / ten kilometers (six miles) / over 60 / more than 50,000）、引号形式（"eat bitterness,"）均按 brief 文本，未经原书逐字验证。
- 不确定项：①个别措辞/标点可能与第 3 版原书有出入；②是否有小标题、照片说明、脚注未知，程序未收录（课文小注为自编释义）；③Hu Zhengsheng 拼写按 brief，未核原书。

## 目标词（10）
accept, basis, convince, ensure, inspire, publicity, remind, respect, series, violence（父级 brief 指定）。课文形式 inspired。另设高频词 10（legend, monk, martial, acrobatics, kickboxing, hardship, endure, suffering, entertain, traditional）与先认识词 30，均为课文中出现的词。

## Reading Skill
Differentiating Main Ideas and Supporting Details（区分主旨与支撑细节），父级 brief 指定（4A 为 Using Context，4B 为本技能）。技能页讲解与练习全部自编，用 B 段（variety of reasons 为主旨、Some/Others/A few 为细节）作例子，未抄教材题。

## 练习题
全部自编，未复现教材练习。六模式：精读（每段主旨 5）/ 词汇（选词 8 + 词库填空 8 + 配对 6）/ 拆句 8 / 理解（阅读 8 + 听力 5 + 数字侦探 6 + 排序 1）/ 技能（主旨细节 5 + 区分方法 4）/ 自查 6，合计 70 星。扫描/细节答案均可在课文中定位，build_app.py verify() 程序化校验（证据句在课文中逐字定位、答案核答案词本身、拆句拼接还原原句）。选项渲染时 Fisher-Yates 打乱、按选项本身判分、重进重打乱；位置分布见 option_position_verification.json。听力题为课文句音频 + 自编问题，音频播完才解锁选项、答完才出现下一题。

## 音频
Kokoro af_heart：句 28（0.9 语速）+ 段 5（由句音频拼接，0.35s 间隔）+ 生词 50（单字首字母大写加句号，0.95 语速；Whisper 不合格者改载体短语）+ 例句 20 + 标题/反馈 5 = 108 条，96 kbps，active-RMS 归一化 -20.5 dBFS。数字口语形式：sixteen centuries / ten kilometers, six miles / over sixty / fifty thousand。Whisper-small 逐条转写验收 108/108 通过（audio_verification.json）。专名处理：口语形式连字符化 Zheng-sheng / Deng-feng（重拼测试转写为 Zhengsheng / Dengfeng，未连字符时误听 Zhengxiang / Dingfeng）；Hu 读作 hoo、Whisper 写 who，裁定为 ASR 变体；Shaolin 变体 Shailen/Shailin 裁定。生词 martial/role/bare 孤立形误听 Marshall/Roll/Bear，改载体短语 Martial arts. / Important role. / Bare hands.（bare/bear 同音裁定）。例句 hardship 原句 learned 被吞尾音，改句重录。待耳检：Hu Zhengsheng、Dengfeng、Shaolin 发音（TTS 中文专名读法未经真人确认）。
