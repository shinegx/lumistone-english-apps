// LumiStone 课程目录（付费门一期）
// 课程体系两条线（2026-12-17 新体系）：
//   中国线：Super Minds 主线（小学）→ Reading Explorer 精读线（初中起）
//   加拿大线：ELA 读写拔高主线（Wonders/WonderSkills，即将上线）
//             + 新移民 ESL 桥（Reading Explorer 衔接）
//             + 中文读写（本地华裔孩子学中文，马立平《中文》体系）
// RE 系列同时在两条线：lines 数组标明；cover 为完整教材封面图。
// 只列已上线单元；在建单元上线后往对应书目 units 里加一行即可。
// trial: true 的单元是免费试玩，可走独立直达链接；已购该书时账号页照常显示全部单元（含 trial）。
window.LUMI_CATALOG = [
  { id: "placement", name: "LumiStone 入学测试", tag: "PLACEMENT TEST", lines: ["cn-placement"], cover: "../placement/assets/mascot.png", stage: "免费 · 家长登录即可测", free: true, units: [
    { id: "placement-grade1", name: "一年级入学测试", path: "../placement/grade1/" },
    { id: "placement-grade2", name: "二年级入学测试", path: "../placement/grade2/" },
    { id: "placement-grade3", name: "三年级入学测试", path: "../placement/grade3/" },
    { id: "placement-grade4", name: "四年级入学测试", path: "../placement/grade4/" },
    { id: "placement-grade5", name: "五年级入学测试", path: "../placement/grade5/" },
    { id: "placement-grade6", name: "六年级入学测试", path: "../placement/grade6/" }
  ]},
  { id: "sm2", name: "Super Minds 2 互动系列", tag: "SUPER MINDS 2", lines: ["cn-sm"], cover: "../shared/covers/sm2.jpg", stage: "小学 · 原版主线", units: [
    { id: "sm2-unit2", name: "Unit 2 · The Zoo", path: "../sm2/unit2-the-zoo/" },
    { id: "sm2-unit3", name: "Unit 3 · Where We Live", path: "../sm2/unit3-where-we-live/" },
    { id: "sm2-unit4", name: "Unit 4 · The Market", path: "../sm2/unit4-the-market/" },
    { id: "sm2-unit5", name: "Unit 5 · Whose Is It?", path: "../sm2/unit5-whose-is-it/", trial: true },
    { id: "sm2-unit6", name: "Unit 6 · People", path: "../sm2/unit6-people/" },
    { id: "sm2-unit7", name: "Unit 7 · Off We Go!", path: "../sm2/unit7-off-we-go/" },
    { id: "sm2-unit8", name: "Unit 8 · Sports Club", path: "../sm2/unit8-sports-club/" },
    { id: "sm2-unit9", name: "Unit 9 · Holiday Plans", path: "../sm2/unit9-holiday-plans/" }
  ]},
  { id: "sm3", name: "Super Minds 3 互动系列", tag: "SUPER MINDS 3", lines: ["cn-sm"], cover: "../shared/covers/sm3.jpg", stage: "小学 · 原版主线", units: [
    { id: "sm3-unit1", name: "Unit 1 · Our School", path: "../sm3/unit1/", trial: true },
    { id: "sm3-unit2", name: "Unit 2 · The Picnic", path: "../sm3/unit2-the-picnic/" },
    { id: "sm3-unit3", name: "Unit 3 · Daily Tasks", path: "../sm3/unit3-daily-tasks/" },
    { id: "sm3-unit4", name: "Unit 4 · Around Town", path: "../sm3/unit4-around-town/" },
    { id: "sm3-unit5", name: "Unit 5 · Under the Sea", path: "../sm3/unit5-under-the-sea/" },
    { id: "sm3-unit6", name: "Unit 6 · Gadgets", path: "../sm3/unit6-gadgets/" }
  ]},
  { id: "re2", name: "Reading Explorer 2 精读系列", tag: "READING EXPLORER 2", lines: ["cn-re", "ca-bridge"], cover: "../shared/covers/re2.jpg", stage: "初中精读 / 新移民桥", units: [
    { id: "re2-unit1a", name: "Unit 1A · Sweet Love", path: "../re2/unit1a/", trial: true },
    { id: "re2-unit1b", name: "Unit 1B · Food for the Future", path: "../re2/unit1b/" },
    { id: "re2-unit2a", name: "Unit 2A · Song of the Humpback", path: "../re2/unit2a/" },
    { id: "re2-unit2b", name: "Unit 2B · The 1,000-Year Bird Song", path: "../re2/unit2b/" },
    { id: "re2-unit3a", name: "Unit 3A · Was King Tut Murdered?", path: "../re2/unit3a/" },
    { id: "re2-unit3b", name: "Unit 3B · Who Killed the Iceman?", path: "../re2/unit3b/" },
    { id: "re2-unit4a", name: "Unit 4A · Living Treasures", path: "../re2/unit4a/" },
    { id: "re2-unit4b", name: "Unit 4B · The Changing Face of Kung Fu", path: "../re2/unit4b/" },
    { id: "re2-unit5a", name: "Unit 5A · The Secrets in the Sand", path: "../re2/unit5a/" }
  ]},
  { id: "ref", name: "Reading Explorer Foundations 精读系列", tag: "READING EXPLORER FOUNDATIONS", lines: ["cn-re", "ca-bridge"], cover: "../shared/covers/ref.jpg", stage: "初中精读 / 新移民桥", units: [
    { id: "ref-unit9b", name: "Unit 9B · The Great Dome of Florence", path: "../ref/unit9b/", trial: true },
    { id: "ref-unit10a", name: "Unit 10A · Wild Weather", path: "../ref/unit10a/" },
    { id: "ref-unit10b", name: "Unit 10B · When Weird Weather Strikes", path: "../ref/unit10b/" },
    { id: "ref-unit11a", name: "Unit 11A · The Mammoth's Tale", path: "../ref/unit11a/" },
    { id: "ref-unit11b", name: "Unit 11B · Monsters of the Deep", path: "../ref/unit11b/" },
    { id: "ref-unit12a", name: "Unit 12A · The Robots are Coming!", path: "../ref/unit12a/" }
  ]},
  { id: "gwf", name: "Great Writing Foundations 大写作", tag: "GREAT WRITING FOUNDATIONS", lines: ["ca-ela"], cover: "../shared/covers/gwf.jpg", stage: "加拿大线 · 句型写作", units: [
    { id: "gwf-unit1", name: "Unit 1 · Sentences", path: "../gwf/unit1-sentences/", trial: true },
    { id: "gwf-unit2", name: "Unit 2 · The Simple Present of Be", path: "../gwf/unit2-simple-present-of-be/" }
  ]},
  { id: "french", name: "Core French 法语核心课", tag: "CORE FRENCH", lines: ["ca-fr"], cover: "../shared/covers/french.jpg", stage: "加拿大线 · 安省法语", units: [
    { id: "french-lesson1", name: "Lesson 1 · Bonjour !", path: "../french/lesson1-bonjour/", trial: true }
  ]},
];

// 体系线定义（展示顺序即数组顺序）
window.LUMI_LINES = [
  { id: "cn-placement", zh: "入学测试 · 免费测评", en: "Placement Test · Free" },
  { id: "cn-sm",     zh: "中国线 · Super Minds 主线",        en: "China · Super Minds Main Line" },
  { id: "cn-re",     zh: "中国线 · Reading Explorer 精读线",  en: "China · Reading Explorer" },
  { id: "ca-ela",    zh: "加拿大线 · ELA 读写拔高主线",       en: "Canada · ELA Reading & Writing" },
  { id: "ca-bridge", zh: "加拿大线 · 新移民 ESL 桥",          en: "Canada · Newcomer ESL Bridge" },
  { id: "ca-zh",     zh: "加拿大线 · 中文读写",               en: "Canada · Chinese Reading & Writing" },
  { id: "ca-fr",     zh: "加拿大线 · Core French 法语",       en: "Canada · Core French" }
];

// 未上线课程：只展示体系位置，无入口、不进激活目录
window.LUMI_COMING = [
  { id: "wonders", name: "Wonders / WonderSkills ELA 读写拔高", tag: "ELA · WONDERS",
    lines: ["ca-ela"], cover: "../shared/covers/wonders.jpg", stage: "G1–G12 · 对标安省课程" },
  { id: "chinese", name: "中文读写 · 马立平《中文》体系", tag: "中文读写",
    lines: ["ca-zh"], cover: "../shared/covers/chinese.jpg", stage: "本地华裔孩子学中文" }
];
