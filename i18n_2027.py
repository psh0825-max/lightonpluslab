# -*- coding: utf-8 -*-
"""2026-12-31 개편 문구의 번역 — 홈, 앱 목록, 라이트온 AI 노트. (en, ja, zh)"""

T5 = {
    "제작 의뢰": ("Start a project", "制作の相談", "委托开发"),
    "제작 의뢰 →": ("Start a project →", "制作の相談 →", "委托开发 →"),

    # ---- 홈
    "1인 앱 스튜디오 · 경기 안양": ("A one-person app studio · Anyang, Korea", "一人のアプリスタジオ · 韓国 安養", "一人应用工作室 · 韩国安养"),
    "회의 정리, 노래 만들기, 강의 노트, 게임까지. 기획부터 개발, 출시, 고객 문의 답변까지 한 사람이 합니다.": (
        "Meeting notes, songs, lecture notes, games. One person plans them, builds them, ships them and answers the support mail.",
        "会議の整理、曲づくり、講義ノート、ゲームまで。企画、開発、公開、お問い合わせの返信まで、すべて一人で行っています。",
        "会议整理、歌曲创作、课堂笔记，还有游戏。从策划、开发、上架到回复用户来信，都由一个人完成。"),
    "앱 둘러보기": ("See the apps", "アプリを見る", "查看应用"),
    "Google Play와 App Store에 모두": ("On both Google Play and the App Store", "Google Play と App Store の両方", "同时上架 Google Play 与 App Store"),
    "만들고 운영하는 사람": ("Person building and running them", "作って運営している人", "开发和运营的人"),
    "Google Play에 9개, App Store에 12개, Chrome 웹 스토어에 1개가 올라가 있습니다.": (
        "Nine on Google Play, twelve on the App Store and one on the Chrome Web Store.",
        "Google Play に9本、App Store に12本、Chrome ウェブストアに1本を公開しています。",
        "Google Play 上有 9 款，App Store 上有 12 款，Chrome 应用商店上有 1 款。"),
    "무료 · 인앱 구매": ("Free · in-app purchases", "無料 · アプリ内課金", "免费 · 含内购"),
    "Android · iOS · 웹": ("Android · iOS · Web", "Android · iOS · Web", "Android · iOS · 网页"),
    "회의를 녹음하면 요약, 결정 사항, 담당자별 할 일이 남습니다. 마감 전날에는 먼저 알려 줍니다.": (
        "Record a meeting and keep the summary, the decisions and who owes what. You get a reminder the day before something is due.",
        "会議を録音すると、要約、決定事項、担当者ごとのタスクが残ります。締め切りの前日にはお知らせします。",
        "录下会议，就能得到摘要、决定事项和每个人的待办。截止前一天会提醒你。"),
    "말한 사람을 나눠 대화를 글로 옮깁니다": ("Transcribes the conversation speaker by speaker", "話した人ごとに分けて会話を文字にします", "区分说话人，把对话转成文字"),
    "“다음 주 화요일” 같은 말을 찾아 일정으로 올립니다": ("Turns phrases like “next Tuesday” into calendar events", "「来週の火曜日」のような言葉を見つけて予定に入れます", "找出“下周二”这类说法，加入日程"),
    "지난 기록에 질문하면 근거가 된 기록과 함께 답합니다": ("Answers questions about past notes and shows which note it used", "過去の記録に質問すると、根拠になった記録と一緒に答えます", "可以向过去的记录提问，回答会附上所依据的记录"),
    "모모아이 영상 · 0:36": ("Watch Momoi", "Momoi の動画 · 0:33", "观看 Momoi 视频"),
    "음악": ("Music", "音楽", "音乐"),
    "첫 곡 무료 · 인앱 구매": ("First song free · in-app purchases", "最初の1曲は無料 · アプリ内課金", "首歌免费 · 含内购"),
    "장르만 고르면 가사부터 보컬까지 들어간 노래 한 곡이 나옵니다.": (
        "Pick a genre and get a complete song, lyrics and vocals included.",
        "ジャンルを選ぶだけで、歌詞も歌声も入った一曲ができあがります。",
        "只要选好曲风，就能得到一首有歌词、有人声的完整歌曲。"),
    "발라드, 트로트, K-Pop 등 서른 가지 장르": ("Thirty genres, from ballads and K-Pop to Afrobeats", "バラード、K-Pop、演歌に近いトロットなど30ジャンル", "抒情、K-Pop、Trot 等三十种曲风"),
    "가사는 AI에게 맡기거나 직접 씁니다": ("Let AI write the lyrics or write your own", "歌詞は AI に任せても、自分で書いても", "歌词可以交给 AI，也可以自己写"),
    "노래 언어: 한국어, 한국어·영어 섞기, 영어, 일본어": ("Sings in Korean, Korean and English mixed, English or Japanese", "歌の言語: 韓国語、韓国語と英語のミックス、英語、日本語", "演唱语言：韩语、韩英混合、英语、日语"),
    "송빗 영상 · 0:42": ("Songbit in 39 seconds", "Songbit の動画（英語）· 0:39", "Songbit 视频（英文）· 0:39"),
    "교육 · 생산성": ("Education · Productivity", "教育 · 仕事効率化", "教育 · 效率"),
    "강의와 회의를 말하는 대로 받아 적고, 요약과 복습 카드로 이어 줍니다.": (
        "Writes down lectures and meetings as people speak, then turns them into summaries and review cards.",
        "講義や会議を話すそばから書き取り、要約と復習カードにつなげます。",
        "边说边记录课堂与会议，再整理成摘要和复习卡片。"),
    "한국어, 영어, 일본어, 중국어를 알아듣습니다": ("Understands Korean, English, Japanese and Chinese", "韓国語、英語、日本語、中国語を聞き取ります", "能听懂韩语、英语、日语和中文"),
    "여러 사람이 말하면 화자를 나눠 적습니다": ("Separates speakers when several people talk", "複数人が話すときは話者を分けて書きます", "多人发言时区分说话人"),
    "외울 내용은 카드로 만들어 잊을 때쯤 다시 보여 줍니다": ("Makes cards from your notes and brings them back before you forget", "覚えたい内容をカードにし、忘れかけた頃にもう一度見せます", "把要记的内容做成卡片，在快忘记时再次出现"),
    "구름 위 섬에서 벌이는 5대5 실시간 대전. 한 판은 12분쯤 걸립니다.": (
        "Real-time 5v5 battles on islands above the clouds. A match takes about 12 minutes.",
        "雲の上の島で戦う5対5のリアルタイム対戦。1試合は約12分です。",
        "在云上岛屿展开的 5v5 实时对战，一局约 12 分钟。"),
    "영웅 20명을 처음부터 모두 무료로": ("All 20 heroes free from the start", "20人のヒーローが最初からすべて無料", "20 位英雄一开始就全部免费"),
    "인터넷 없이 AI와 대전, 온라인 5대5, 친구와 한 팀": ("Offline against AI, online 5v5, or on a team with friends", "オフラインの AI 対戦、オンライン5対5、友だちと同じチーム", "离线对战 AI、在线 5v5、与好友组队"),
    "가입 없이 시작하고, 13개 언어를 지원합니다": ("No sign-up, 13 languages", "登録なしで始められ、13言語に対応", "无需注册，支持 13 种语言"),
    "중요한 대화를 앞두고 AI와 먼저 말해 보는 연습 코치.": ("Practice an important conversation out loud with AI before you have it.", "大事な会話の前に、AI と声に出して練習できるコーチ。", "重要谈话之前，先和 AI 开口练一遍。"),
    "외국인을 위한 한글 읽기 앱. 마흔 글자를 획순과 소리로 익힙니다.": ("Learn to read Korean. All forty letters, with stroke order and sound.", "ハングルが読めるようになるアプリ。40文字を書き順と音で覚えます。", "学会认读韩文。四十个字母，配笔顺与发音。"),
    "아기 호랑이 호야와 자음·모음부터 낱말까지. 소리와 획순으로 배우는 유아 한글.": ("Hangul for young children, from letters to words, with sounds, stroke order and Hoya the baby tiger.", "子トラのホヤと、文字から単語まで。音と書き順で学ぶ幼児向けハングル。", "和小老虎 Hoya 一起，从字母学到单词。配发音与笔顺的幼儿韩文。"),
    "영수증AI": ("Receipt AI", "レシート AI", "收据 AI"),
    "영수증 사진 한 장으로 가게, 금액, 항목을 읽어 월별 지출로 정리합니다.": ("Reads the shop, amount and items from a receipt photo and files them by month. Korea only.", "レシートの写真から店名、金額、品目を読み取り、月ごとの支出にまとめます。韓国のみ。", "从收据照片读取店名、金额和项目，按月整理支出。仅限韩国。"),
    "노딱AI": ("Noddak AI", "ノタク AI", "Noddak AI"),
    "주정차 과태료 통지서를 찍으면 이의신청 가능성을 살피고 신청서 초안을 씁니다.": ("Photograph a Korean parking fine to check the grounds for appeal and get a draft letter. Korea only.", "韓国の駐車違反通知を撮ると、異議申し立ての可能性を調べて下書きを作ります。韓国のみ。", "拍下韩国违停罚单，分析申诉可能性并起草申请书。仅限韩国。"),
    "오목·알까기·바둑·장기·체스를 한 앱에. 컴퓨터 10단계와 2인 대국.": ("Gomoku, Alkkagi, Go, Janggi and chess in one app. Ten computer levels, or two players.", "五目並べ、アルカギ、囲碁、チャンギ、チェスを一つのアプリに。コンピューター10段階と2人対局。", "五子棋、弹棋、围棋、韩国象棋、国际象棋合为一款。电脑 10 个等级，也可双人对弈。"),
    "한 번 사면 끝나는 정통 타워 디펜스. 광고가 없고 인터넷 없이도 됩니다.": ("A classic tower defense you buy once. No ads, and it works offline.", "一度買えば終わりの正統派タワーディフェンス。広告なし、オフライン対応。", "一次买断的经典塔防。没有广告，离线也能玩。"),
    "사방에서 몰려오는 적으로부터 코어를 지키는 웨이브 디펜스.": ("Hold the core against waves coming from every side.", "四方から押し寄せる敵からコアを守るウェーブディフェンス。", "抵御四面八方涌来的敌人，守住核心。"),
    "API 키를 크롬 안에 암호화해 보관하는 금고. 키 5개까지 무료.": ("A vault that keeps your API keys encrypted inside Chrome. Free for up to five keys.", "API キーを Chrome の中で暗号化して保管する金庫。5個まで無料。", "把 API 密钥加密保存在 Chrome 里的保险箱。5 个以内免费。"),
    "설치 없이 웹에서 바로": ("On the web, nothing to install", "インストールせず、ウェブですぐに", "无需安装，网页即用"),
    "눌러서 바로 쓰는 게임과 생활 도구입니다.": ("Games and everyday tools that open with a click. Most of the tools are in Korean.", "クリックするだけで使えるゲームと生活ツールです。ツールの多くは韓国語です。", "点开即可使用的游戏和生活工具。工具大多为韩语。"),
    "도시를 삼키며 커지는 구멍 게임. 무한 모드, 2분 러시, 배틀로얄.": ("A hole that grows by swallowing a city. Endless, two-minute rush and battle royale.", "街をのみ込んで大きくなる穴のゲーム。エンドレス、2分ラッシュ、バトルロイヤル。", "吞下城市、越变越大的黑洞。无尽、两分钟冲刺、大逃杀三种模式。"),
    "집밥 레시피 300가지": ("300 Korean home recipes", "韓国の家庭料理 300レシピ", "300 道韩国家常菜"),
    "가족 인원과 예산에 맞춰 재료 분량과 장보기 목록을 계산합니다.": ("Works out quantities and a shopping list for your household and budget.", "家族の人数と予算に合わせて、材料の分量と買い物リストを計算します。", "按家庭人数和预算计算用量与购物清单。"),
    "수전, 배수 트랩, 모헤어, 거름망. 치수를 넣으면 맞는 규격과 부속을 알려 줍니다.": ("Taps, drain traps, weatherstrips, strainers. Enter a measurement and see which size and parts fit.", "蛇口、排水トラップ、すき間テープ、ゴミ受け。寸法を入れると合う規格と部品がわかります。", "水龙头、排水弯管、密封毛条、过滤网。输入尺寸就能知道合适的规格和配件。"),
    "마음을 말하거나 적으면 어울리는 성경 구절을 찾아 줍니다.": ("Say or type how you feel and it finds a Bible verse that fits.", "気持ちを話すか書くと、合う聖書の一節を探します。", "说出或写下心情，就能找到合适的圣经经文。"),
    "App Store 앱과 같은 게임을 브라우저에서 해 볼 수 있습니다.": ("The same game as the App Store version, playable in the browser.", "App Store 版と同じゲームをブラウザで遊べます。", "与 App Store 版本相同的游戏，可在浏览器中游玩。"),
    "반려동물 사진을 올리면 그 아이의 시점으로 일기를 써 줍니다.": ("Upload a photo of your pet and it writes a diary from the pet's point of view.", "ペットの写真を載せると、その子の目線で日記を書きます。", "上传宠物照片，以它的视角写日记。"),
    "문제를 사진으로 찍으면 초등부터 수능까지 단계별로 풀어 줍니다.": ("Photograph a maths problem and see it solved step by step, from primary school to the Korean college exam.", "問題を撮ると、小学校から大学入試まで段階を追って解きます。", "拍下题目，从小学到高考逐步讲解。"),
    "전체 앱 보기": ("See everything", "すべて見る", "查看全部"),
    "앱 제작 의뢰": ("Have an app built", "アプリ制作のご相談", "委托开发应用"),
    "위 앱들을 만든 방식 그대로, 기획부터 스토어 등록과 인앱결제 연동, 운영까지 한 사람이 이어서 맡습니다.": (
        "The same way the apps above were made: one person takes it from plan to store listing, payments and daily running.",
        "上のアプリと同じやり方で、企画からストア登録、アプリ内課金、運営まで一人が続けて担当します。",
        "与上面这些应用相同的做法：从策划到上架、内购接入和运营，由同一个人负责到底。"),
    "2~6주 안에 첫 버전": ("A first version in 2–6 weeks", "2〜6週間で最初の版", "2～6 周做出第一版"),
    "실제로 동작하는 첫 버전을 만들어 사용자 반응부터 확인합니다.": ("A working version comes first, so real users can react to it.", "実際に動く最初の版を作り、まず利用者の反応を確かめます。", "先做出能实际运行的版本，看用户反应。"),
    "AI 기능 연동": ("AI features", "AI 機能の組み込み", "接入 AI 功能"),
    "음성 인식, 화자 구분, 요약, 이미지와 음악 생성을 직접 서비스에 붙여 운영하고 있습니다.": ("Speech recognition, speaker separation, summaries, image and music generation all run in the live apps above.", "音声認識、話者の区別、要約、画像と音楽の生成を、実際のサービスで運営しています。", "语音识别、说话人区分、摘要、图像与音乐生成，都已在上述应用中实际运行。"),
    "스토어 출시까지": ("All the way to the stores", "ストア公開まで", "直到上架"),
    "웹과 앱 배포, 스토어 심사, 인앱결제 연동까지 마칩니다.": ("Web and app release, store review and in-app purchases are included.", "ウェブとアプリの公開、ストア審査、アプリ内課金まで行います。", "包括网页与应用发布、商店审核和内购接入。"),
    "출시 후 30일 무상 수정": ("30 days of free fixes after launch", "公開後30日間は無償で修正", "上线后 30 天免费修改"),
    "소스 코드는 모두 넘겨 드립니다.": ("You receive all of the source code.", "ソースコードはすべてお渡しします。", "源代码全部移交。"),
    "모모아이, 송빗, 라이트온 AI 노트, 님브리아를 만드는 1인 앱 스튜디오. 앱 14개를 Google Play와 App Store에 내고 운영합니다.": (
        "The one-person studio behind Momoi, Songbit, LightOn AI Note and Nimbria. Fourteen apps, live on Google Play and the App Store.",
        "Momoi、Songbit、LightOn AI ノート、Nimbria を作る一人のアプリスタジオ。14本のアプリを Google Play と App Store で運営しています。",
        "Momoi、Songbit、LightOn AI 笔记、Nimbria 背后的一人工作室。14 款应用已上架 Google Play 与 App Store。"),
    "모모아이 회의 정리 화면 — 요약, 핵심 내용, 결정 사항, 할 일": ("Momoi meeting screen: summary, key points, decisions and tasks", "Momoi の会議画面。要約、要点、決定事項、タスク", "Momoi 会议页面：摘要、要点、决定事项与待办"),
    "송빗 만들기 화면 — 장르 카드와 바로 만들기 버튼": ("Songbit create screen: genre cards and the Create now button", "Songbit の作成画面。ジャンルカードと作成ボタン", "Songbit 创作页面：曲风卡片与创建按钮"),
    "라이트온 AI 노트 편집 화면 — 형광펜과 밑줄을 그은 강의 노트": ("LightOn AI Note editor: a lecture note with highlights and underlines", "LightOn AI ノートの編集画面。マーカーと下線を引いた講義ノート", "LightOn AI 笔记 编辑页面：带荧光笔和下划线的课堂笔记"),
    "모모아이 홈 화면 — 오늘 할 일과 일정, 긴급 항목": ("Momoi home: today's tasks, schedule and urgent items", "Momoi のホーム。今日のタスク、予定、緊急項目", "Momoi 首页：今日待办、日程与紧急事项"),
    "송빗 재생 화면 — 노래에 맞춰 흐르는 가사": ("Songbit player: lyrics that follow the song", "Songbit の再生画面。歌に合わせて流れる歌詞", "Songbit 播放页面：随歌曲滚动的歌词"),
    "라이트온 AI 노트 요약 화면 — 핵심 요약과 키포인트": ("LightOn AI Note summary: gist and key points", "LightOn AI ノートの要約画面。要約とキーポイント", "LightOn AI 笔记 摘要页面：核心摘要与要点"),
    "Lens 화면 — 렌즈 단면도와 광선, 면 데이터 표": ("Lens: a lens cross-section with rays and the surface table", "Lens の画面。レンズ断面図と光線、面データの表", "Lens 页面：镜头剖面、光线与面数据表"),
    "회의를 녹음하면 요약, 할 일, 일정으로 정리하고 마감 전날 알려 주는 앱.": ("Turns meeting recordings into summaries, tasks and events, with a reminder the day before a due date.", "会議の録音を要約、タスク、予定に整理し、締め切り前日に知らせるアプリ。", "把会议录音整理成摘要、待办和日程，并在截止前一天提醒。"),
    "영수증 사진으로 가게, 금액, 항목을 읽어 월별 지출로 정리하는 앱.": ("Reads receipts from photos and files spending by month.", "レシートの写真を読み取り、月ごとの支出にまとめるアプリ。", "读取收据照片，按月整理支出的应用。"),
    "주정차 과태료 통지서를 찍으면 이의신청 가능성을 살피고 신청서 초안을 쓰는 앱.": ("Checks a Korean parking fine for grounds to appeal and drafts the letter.", "韓国の駐車違反通知から異議申し立ての可能性を調べ、下書きを作るアプリ。", "分析韩国违停罚单的申诉可能性并起草申请书的应用。"),

    # ---- 앱 목록
    "스토어에 출시한 앱 14개와 설치 없이 웹에서 바로 쓰는 서비스입니다.": ("Fourteen apps on the stores, plus services that run on the web with nothing to install.", "ストアに公開した14本のアプリと、インストールせずウェブで使えるサービスです。", "14 款已上架的应用，以及无需安装、网页即用的服务。"),
    "웹에서 바로 쓰는 서비스": ("Services on the web", "ウェブで使えるサービス", "网页服务"),
    "브라우저 게임": ("Browser games", "ブラウザゲーム", "浏览器游戏"),
    "전체 앱": ("All apps", "すべてのアプリ", "全部应用"),

    # ---- 소개
    '"기능 추가"가 아니라 "사용자가 계속 쓰는 흐름"을 만듭니다. AI 앱을 직접 만들어 Google Play와 App Store에 출시하고 운영하는 1인 스튜디오.': (
        "We build the flow people keep coming back to, not one more feature. A one-person studio that makes AI apps, ships them to Google Play and the App Store, and runs them.",
        "「機能の追加」ではなく「使い続けられる流れ」を作ります。AI アプリを自分で作り、Google Play と App Store に公開して運営する一人のスタジオです。",
        "我们做的不是“多一个功能”，而是“让人愿意一直用的流程”。自己开发 AI 应用，上架 Google Play 与 App Store 并持续运营的一人工作室。"),
    "GPT · Gemini · Claude · Soniox 전사·화자 분리 · Vision · TTS · RAG · 임베딩": (
        "GPT · Gemini · Claude · Soniox transcription and speaker separation · Vision · TTS · RAG · Embeddings",
        "GPT · Gemini · Claude · Soniox 文字起こし・話者分離 · Vision · TTS · RAG · 埋め込み",
        "GPT · Gemini · Claude · Soniox 转写与说话人分离 · Vision · TTS · RAG · 向量嵌入"),
    "스토어: 님브리아 · 모모아이 · 송빗 · 라이트온 AI 노트 · SayBetter AI · 쿠폰북 · Hangul Lab · 가나다 놀이 · 돌맹이 아레나 · 타워 디펜스 · CORE SIEGE · 영수증AI · 노딱AI · Sidekey (Google Play 9개, App Store 12개, Chrome 웹 스토어 1개). 웹: 녹취록AI · 멍냥로그 · 수학친구 · 말씀찾기 등 운영 중.": (
        "Stores: Nimbria · Momoi · Songbit · LightOn AI Note · SayBetter AI · Coupon Book · Hangul Lab · Ganada Play · Stone Arena · Tower Defense · CORE SIEGE · Receipt AI · Noddak AI · Sidekey (nine on Google Play, twelve on the App Store, one on the Chrome Web Store). Web: Transcript AI · Pet Log · Math Friend · Bible Search and more.",
        "ストア: Nimbria · Momoi · Songbit · LightOn AI ノート · SayBetter AI · クーポンブック · Hangul Lab · ガナダ遊び · ストーンアリーナ · タワーディフェンス · CORE SIEGE · レシート AI · ノタク AI · Sidekey（Google Play 9本、App Store 12本、Chrome ウェブストア 1本）。ウェブ: 録取録 AI · わんにゃんログ · 数学フレンド · みことば検索など運営中。",
        "商店：Nimbria · Momoi · Songbit · LightOn AI 笔记 · SayBetter AI · 优惠券本 · Hangul Lab · Ganada 识字 · 石子竞技场 · 塔防 · CORE SIEGE · 收据 AI · Noddak AI · Sidekey（Google Play 9 款、App Store 12 款、Chrome 应用商店 1 款）。网页：录音笔录 AI · 宠物日志 · 数学伙伴 · 经文检索等持续运营中。"),
    "LightOn Plus Lab — AI 앱을 직접 만들어 Google Play와 App Store에 출시하고 운영하는 1인 개발 스튜디오.": (
        "LightOn Plus Lab is a one-person studio that builds AI apps, ships them to Google Play and the App Store, and runs them.",
        "LightOn Plus Lab — AI アプリを自分で作り、Google Play と App Store に公開して運営する一人の開発スタジオ。",
        "LightOn Plus Lab — 自己开发 AI 应用，上架 Google Play 与 App Store 并持续运营的一人开发工作室。"),

    # ---- 라이트온 AI 노트
    "라이트온 AI 노트: 강의와 회의를 받아 적고 복습까지 — LightOn Plus Lab": (
        "LightOn AI Note: lecture and meeting notes you can review — LightOn Plus Lab",
        "LightOn AI ノート: 講義と会議を書き取り、復習まで — LightOn Plus Lab",
        "LightOn AI 笔记：记录课堂与会议，直到复习 — LightOn Plus Lab"),
    "강의, 회의, 설교를 말하는 대로 받아 적고 요약, 퀴즈, 복습 카드로 이어 주는 노트 앱. 한국어·영어·일본어·중국어 지원. Android와 iPhone.": (
        "Writes down lectures, meetings and sermons as people speak, then makes summaries, quizzes and review cards. Korean, English, Japanese and Chinese. For Android and iPhone.",
        "講義、会議、説教を話すそばから書き取り、要約、クイズ、復習カードにするノートアプリ。韓国語・英語・日本語・中国語対応。Android と iPhone。",
        "边说边记录课堂、会议与讲道，并生成摘要、测验和复习卡片的笔记应用。支持韩语、英语、日语、中文。Android 与 iPhone。"),
    "말하는 동안": ("Notes that write", "話しているあいだに", "说话的同时"),
    "노트가 써집니다": ("themselves as you listen", "ノートができあがる", "笔记就写好了"),
    "강의, 회의, 설교를 녹음하면 들리는 말이 바로 글자가 됩니다. 끝나면 요약하고, 외울 것은 복습 카드로 만들어 줍니다.": (
        "Record a lecture, meeting or sermon and the words appear as they are spoken. Afterwards you get a summary, and review cards for what you need to remember.",
        "講義、会議、説教を録音すると、聞こえた言葉がその場で文字になります。終わったら要約し、覚えたいことは復習カードにします。",
        "录下课堂、会议或讲道，听到的话立刻变成文字。结束后自动摘要，要记的内容做成复习卡片。"),
    "무료로 매달 60분 녹음할 수 있습니다. 광고는 없습니다.": ("60 minutes of recording free every month. No ads.", "毎月60分まで無料で録音できます。広告はありません。", "每月可免费录音 60 分钟。没有广告。"),
    "한 사람이 말할 때, 여러 사람이 말할 때": ("One person talking, or several", "一人が話すとき、何人も話すとき", "一个人讲，还是几个人讲"),
    "녹음을 시작하기 전에 모드를 고릅니다.": ("Choose a mode before you start recording.", "録音を始める前にモードを選びます。", "开始录音前先选好模式。"),
    "한 사람 모드": ("One speaker", "一人モード", "单人模式"),
    "강의, 설교, 연설. 말하는 즉시 화면에 글자가 쌓입니다.": ("Lectures, sermons, talks. The words build up on screen as they are spoken.", "講義、説教、スピーチ。話すそばから画面に文字が増えていきます。", "课堂、讲道、演讲。说出的话立刻出现在屏幕上。"),
    "여러 사람 모드": ("Several speakers", "複数人モード", "多人模式"),
    "회의, 토론, 인터뷰. 누가 한 말인지 나눠 적습니다.": ("Meetings, discussions, interviews. Shows who said what.", "会議、討論、インタビュー。誰の発言かを分けて書きます。", "会议、讨论、采访。分别记录是谁说的。"),
    "전사 분야": ("Transcription field", "文字起こしの分野", "转写领域"),
    "설교·성경, 의료, 법률, IT, 경영, 학술 중에서 고르면 그 분야 용어를 더 잘 알아듣습니다.": (
        "Pick sermon and Bible, medical, legal, IT, business or academic and it recognises that field's terms better.",
        "説教・聖書、医療、法律、IT、経営、学術から選ぶと、その分野の用語をよりよく聞き取ります。",
        "从讲道·圣经、医疗、法律、IT、经营、学术中选择，能更准确地识别该领域术语。"),
    "긴 녹음은 요약으로, 막히는 곳은 질문으로": ("Summaries for long recordings, answers when you're stuck", "長い録音は要約で、わからない所は質問で", "长录音看摘要，不懂就提问"),
    "핵심 요약, 키포인트, 챕터별 정리, 용어 설명을 한 번에 만듭니다.": ("The gist, key points, a chapter breakdown and a glossary, made in one go.", "要約、キーポイント、章ごとの整理、用語の説明を一度に作ります。", "一次生成核心摘要、要点、分章整理和术语解释。"),
    "노트 내용을 아는 AI 튜터에게 “이 부분 다시 설명해 줘”라고 물어보세요.": ("Ask a tutor that has read your note: “explain this part again”.", "ノートの内容を知っている AI チューターに「ここをもう一度説明して」と聞けます。", "向读过你笔记的 AI 导师提问：“这部分再解释一遍”。"),
    "외국어 강의는 요약을 번역해서 볼 수 있습니다.": ("Lecture in another language? Read the summary in translation.", "外国語の講義は、要約を翻訳して読めます。", "外语课程可以把摘要翻译后再看。"),
    "강의 자료 PDF나 동영상을 노트와 나란히 띄웁니다.": ("Keep the PDF handout or a video open next to your note.", "講義資料の PDF や動画をノートと並べて表示できます。", "可把课件 PDF 或视频与笔记并排显示。"),
    "잊을 때쯤 다시 물어봅니다": ("It asks again just before you forget", "忘れかけた頃に、もう一度", "快忘记时，再问你一遍"),
    "노트에서 카드와 퀴즈를 만들고, 복습할 날이 되면 알려 줍니다.": ("Cards and quizzes come from your own notes, with a reminder on review day.", "ノートからカードとクイズを作り、復習の日になったら知らせます。", "从笔记生成卡片和测验，到了复习日会提醒你。"),
    "맞힌 카드는 간격을 늘리고 틀린 카드는 금방 다시 보여 줍니다.": ("Cards you know come back later; cards you miss come back soon.", "正解したカードは間隔をあけ、間違えたカードはすぐにまた出します。", "答对的卡片间隔拉长，答错的很快再出现。"),
    "짧은 답은 뜻으로 채점해서 표현이 달라도 맞으면 정답입니다.": ("Short answers are graded on meaning, so different wording still counts.", "短い答えは意味で採点するので、表現が違っても正解になります。", "简答按意思评分，表达不同但意思对也算正确。"),
    "완성한 노트는 PDF나 Word로 내보냅니다.": ("Export the finished note as PDF or Word.", "完成したノートは PDF や Word で書き出せます。", "完成的笔记可导出为 PDF 或 Word。"),
    "요금": ("Plans", "料金", "价格"),
    "무료": ("Free", "無料", "免费"),
    "매달 녹음 60분, AI 요약 5회": ("60 minutes of recording and 5 AI summaries a month", "毎月 録音60分、AI 要約5回", "每月录音 60 分钟、AI 摘要 5 次"),
    "프로": ("Pro", "プロ", "Pro"),
    "월 ₩4,900": ("₩4,900 / month", "月 ₩4,900", "₩4,900 / 月"),
    "매달 녹음 600분, AI 요약 무제한": ("600 minutes of recording a month, unlimited AI summaries", "毎月 録音600分、AI 要約は無制限", "每月录音 600 分钟、AI 摘要不限次数"),
    "맥스": ("Max", "マックス", "Max"),
    "월 ₩9,900": ("₩9,900 / month", "月 ₩9,900", "₩9,900 / 月"),
    "매달 녹음 1,500분, AI 요약 무제한": ("1,500 minutes of recording a month, unlimited AI summaries", "毎月 録音1,500分、AI 要約は無制限", "每月录音 1,500 分钟、AI 摘要不限次数"),
    "한국 스토어 가격입니다. 다른 나라에서는 스토어에 표시된 금액이 적용됩니다. 구독은 매달 자동 갱신되며 스토어에서 언제든 해지할 수 있습니다.": (
        "Prices are for the Korean stores. Elsewhere, the price shown in your store applies. Subscriptions renew monthly and can be cancelled in the store at any time.",
        "韓国のストアの価格です。ほかの国ではストアに表示された金額になります。定期購入は毎月自動更新され、ストアでいつでも解約できます。",
        "以上为韩国商店价格，其他国家以商店显示为准。订阅按月自动续期，可随时在商店取消。"),
    "자주 묻는 질문": ("Questions people ask", "よくある質問", "常见问题"),
    "두 시간 강의 중에 화면이 잠기거나 전화가 오면 어떻게 되나요?": ("What if the screen locks or a call comes in during a two-hour lecture?", "2時間の講義中に画面がロックされたり、電話が来たりしたら？", "两小时的课上，屏幕锁定或来电话会怎样？"),
    "강의 녹음은 화면이 잠겨도 계속되도록 만들었습니다. 전화를 받는 동안에는 통화가 마이크를 쓰기 때문에 그 사이의 소리는 녹음되지 않고, 통화가 끝나면 다시 듣기 시작하도록 되어 있습니다. 회의용 모드는 통화 중 멈추며, 저절로 이어지지 않으면 재개 버튼을 누르면 됩니다. 무료는 매달 60분이라 두 시간 강의에는 프로나 맥스가 필요합니다.": (
        "Lecture recording is designed to keep running when the screen locks. A phone call takes over the microphone, so audio during the call isn't captured; the app is designed to start listening again after the call ends. In the meeting modes, recording pauses for the call, and there's a Resume button if it doesn't restart by itself. The free plan includes 60 minutes a month, so a two-hour lecture needs Pro or Max.",
        "講義の録音は、画面がロックされても続くように作られています。通話中は電話がマイクを使うため、その間の音は録音されません。通話が終わると、再び聞き取りを始めるようになっています。会議用のモードは通話中に一時停止し、自動で再開しない場合は再開ボタンを押してください。無料プランは毎月60分なので、2時間の講義にはプロかマックスが必要です。",
        "课堂录音的设计是锁屏后仍继续。通话期间麦克风被电话占用，这段声音不会被录下；通话结束后应用会重新开始聆听。会议模式在通话时暂停，如未自动继续，可点击“继续”按钮。免费版每月 60 分钟，因此两小时的课程需要 Pro 或 Max。"),
    "한국어와 영어를 섞어 말해도 되나요?": ("Can people mix Korean and English?", "韓国語と英語が混ざっても大丈夫ですか？", "韩语和英语混着说可以吗？"),
    "네. 언어 설정의 기본값이 자동이라 말한 언어 그대로 적습니다. 번역하지 않습니다. 설교는 설정의 전사 분야에서 “설교·성경”을 고르세요. 요약할 언어는 따로 정할 수 있습니다.": (
        "Yes. Speech recognition is set to Automatic by default, so each language is written down as spoken, not translated. For sermons, choose “Sermon & Bible” under Transcription field in Settings. You can set the summary language separately.",
        "はい。言語設定の初期値は自動なので、話した言語のまま書き取り、翻訳はしません。説教の場合は、設定の文字起こしの分野で「説教・聖書」を選んでください。要約の言語は別に設定できます。",
        "可以。语言设置默认为自动，会按所说的语言原样记录，不做翻译。讲道请在设置的转写领域中选择“讲道·圣经”。摘要语言可单独设置。"),
    "노트는 어디에 저장되나요?": ("Where are my notes kept?", "ノートはどこに保存されますか？", "笔记保存在哪里？"),
    "노트는 기기에 암호화해 저장하며 클라우드 동기화는 없습니다. 휴대폰을 바꾸기 전에 앱의 백업 기능으로 옮겨 주세요.": (
        "On your device, encrypted. There is no cloud sync, so use the backup feature in the app before you change phones.",
        "端末に暗号化して保存します。クラウド同期はありません。機種変更の前に、アプリのバックアップ機能で移してください。",
        "加密保存在你的设备上，没有云同步。更换手机前，请用应用内的备份功能转移。"),
    "녹음 중에 인터넷이 끊기면요?": ("What if the connection drops while recording?", "録音中にインターネットが切れたら？", "录音时断网怎么办？"),
    "녹음은 기기에 먼저 저장됩니다. 연결이 돌아오면 이어서 글자로 옮깁니다.": ("The recording is saved on the device first. When the connection returns, transcription picks up from there.", "録音はまず端末に保存されます。接続が戻ると、続きを文字にします。", "录音会先保存在设备上，恢复连接后继续转成文字。"),
    "다른 질문은": ("Something else? Write to", "その他のご質問は", "其他问题请联系"),
    "다음 강의부터 써 보세요": ("Try it at your next lecture", "次の講義から使ってみませんか", "从下一堂课开始用吧"),
    "설치는 무료이고, 매달 60분까지 그냥 쓸 수 있습니다.": ("It's free to install, and the first 60 minutes each month cost nothing.", "インストールは無料で、毎月60分まで料金はかかりません。", "免费安装，每月 60 分钟以内无需付费。"),
    "라이트온 AI 노트 목록 화면 — 강의, 회의, 설교 노트와 오늘 복습할 카드": ("LightOn AI Note list: lecture, meeting and sermon notes", "LightOn AI ノートの一覧。講義、会議、説教のノート", "LightOn AI 笔记 列表：课堂、会议与讲道笔记"),
    "회의 노트 화면 — 화자별로 나뉜 대화": ("A meeting note split by speaker", "話者ごとに分かれた会議ノート", "按说话人区分的会议笔记"),
    "설교 노트 화면 — 밑줄을 그은 본문": ("A sermon note with underlined text", "下線を引いた説教ノート", "带下划线的讲道笔记"),
    "AI 요약 화면 — 핵심 요약과 키포인트": ("AI summary with the gist and key points", "AI 要約の画面。要約とキーポイント", "AI 摘要页面：核心摘要与要点"),
    "복습 카드 화면 — 교착 상태의 네 가지 조건을 묻는 카드": ("A review card asking for the four conditions for deadlock", "デッドロックの4つの条件を問う復習カード", "询问死锁四个条件的复习卡片"),
}

import io as _io, re as _re


def _momoi_pill():
    """모모아이 영상은 한국어·일본어판만 있다. 영어·중국어판에는 단추를 두지 않는다."""
    src = _io.open("_src/index.html", encoding="utf-8").read()
    return _re.search(r'<button class="vpill" type="button" data-video="video/ad-momoi-ko\.mp4">.*?</button>',
                      src, _re.S).group(0)


_PILL = _momoi_pill()
BLOCKS5 = {
    _PILL: {"en": "", "zh": "",
            "ja": _PILL.replace("모모아이 영상 · 0:36", "Momoi の動画 · 0:33")},
    "https://lightonpluslab.com/img/og-ko.jpg": {c: "https://lightonpluslab.com/img/og-%s.jpg" % ("ja" if c == "ja" else "en") for c in ("en", "ja", "zh")},
    "https://lightonpluslab.com/img/og-ainote-ko.jpg": {c: "https://lightonpluslab.com/img/og-ainote-en.jpg" for c in ("en", "ja", "zh")},
}
