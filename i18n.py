"""Hand-written translations for STEM Pathways NYC.

English text is the key. Any string without a translation falls back to
English, and the automatic translator covers the rest of the page.

Languages: Spanish (es), Simplified Chinese (zh-CN), Bengali (bn),
Haitian Creole (ht). Codes match Google Translate's language codes.
"""

from __future__ import annotations

LANGUAGES = {
    "en": "English",
    "es": "Español",
    "zh-CN": "简体中文",
    "bn": "বাংলা",
    "ht": "Kreyòl ayisyen",
}

DEFAULT_LANGUAGE = "en"


def normalize_language(code):
    code = str(code or "").strip()
    if code in LANGUAGES:
        return code
    lowered = code.lower()
    for known in LANGUAGES:
        if known.lower() == lowered:
            return known
    if lowered.startswith("zh"):
        return "zh-CN"
    return DEFAULT_LANGUAGE


# key: {lang: text}
STRINGS = {
    # ---------------- Language picker ----------------
    "Language": {
        "es": "Idioma",
        "zh-CN": "语言",
        "bn": "ভাষা",
        "ht": "Lang",
    },

    # ---------------- Sidebar ----------------
    "HOME": {"es": "INICIO", "zh-CN": "主页", "bn": "হোম", "ht": "AKÈY"},
    "DISCOVER": {"es": "DESCUBRIR", "zh-CN": "探索", "bn": "খুঁজুন", "ht": "DEKOUVRI"},
    "MY PROGRESS": {"es": "MI PROGRESO", "zh-CN": "我的进度", "bn": "আমার অগ্রগতি", "ht": "PWOGRÈ MWEN"},
    "TOOLS": {"es": "HERRAMIENTAS", "zh-CN": "工具", "bn": "টুলস", "ht": "ZOUTI"},
    "ACCOUNT": {"es": "CUENTA", "zh-CN": "账户", "bn": "অ্যাকাউন্ট", "ht": "KONT"},
    "ADMIN": {"es": "ADMINISTRACIÓN", "zh-CN": "管理", "bn": "অ্যাডমিন", "ht": "ADMIN"},
    "Dashboard": {"es": "Panel principal", "zh-CN": "主页面板", "bn": "ড্যাশবোর্ড", "ht": "Tablo prensipal"},
    "My STEM Pathway": {"es": "Mi camino STEM", "zh-CN": "我的 STEM 路径", "bn": "আমার STEM পথ", "ht": "Chemen STEM mwen"},
    "Opportunities": {"es": "Oportunidades", "zh-CN": "机会", "bn": "সুযোগসমূহ", "ht": "Opòtinite"},
    "Deadline Calendar": {"es": "Calendario de fechas límite", "zh-CN": "截止日期日历", "bn": "শেষ তারিখের ক্যালেন্ডার", "ht": "Kalandriye dat limit"},
    "College Suggestions": {"es": "Universidades sugeridas", "zh-CN": "大学推荐", "bn": "কলেজের পরামর্শ", "ht": "Kolèj yo sijere"},
    "Project Explorer": {"es": "Explorador de proyectos", "zh-CN": "项目探索", "bn": "প্রজেক্ট খুঁজুন", "ht": "Eksplore pwojè"},
    "Resources": {"es": "Recursos", "zh-CN": "资源", "bn": "রিসোর্স", "ht": "Resous"},
    "My Applications": {"es": "Mis solicitudes", "zh-CN": "我的申请", "bn": "আমার আবেদন", "ht": "Aplikasyon mwen"},
    "Favorite Colleges": {"es": "Universidades favoritas", "zh-CN": "收藏的大学", "bn": "পছন্দের কলেজ", "ht": "Kolèj mwen pi renmen"},
    "GPA Calculator": {"es": "Calculadora de GPA", "zh-CN": "GPA 计算器", "bn": "GPA ক্যালকুলেটর", "ht": "Kalkilatè GPA"},
    "Feedback": {"es": "Comentarios", "zh-CN": "反馈", "bn": "মতামত", "ht": "Kòmantè"},
    "My Profile": {"es": "Mi perfil", "zh-CN": "我的资料", "bn": "আমার প্রোফাইল", "ht": "Pwofil mwen"},
    "Sign Out": {"es": "Cerrar sesión", "zh-CN": "退出登录", "bn": "সাইন আউট", "ht": "Dekonekte"},
    "Admin Dashboard": {"es": "Panel de administración", "zh-CN": "管理面板", "bn": "অ্যাডমিন ড্যাশবোর্ড", "ht": "Tablo admin"},
    "Grade": {"es": "Grado", "zh-CN": "年级", "bn": "গ্রেড", "ht": "Klas"},
    "Contact": {"es": "Contacto", "zh-CN": "联系我们", "bn": "যোগাযোগ", "ht": "Kontak"},
    "Have feedback, questions, or suggestions?": {
        "es": "¿Tienes comentarios, preguntas o sugerencias?",
        "zh-CN": "有反馈、问题或建议吗？",
        "bn": "কোনো মতামত, প্রশ্ন বা পরামর্শ আছে?",
        "ht": "Ou gen kòmantè, kesyon oswa sijesyon?",
    },
    "Explore • Build • Discover": {
        "es": "Explora • Crea • Descubre",
        "zh-CN": "探索 • 创造 • 发现",
        "bn": "খুঁজুন • তৈরি করুন • আবিষ্কার করুন",
        "ht": "Eksplore • Konstwi • Dekouvri",
    },

    # ---------------- Sign-in and greetings ----------------
    "Sign In": {"es": "Iniciar sesión", "zh-CN": "登录", "bn": "সাইন ইন", "ht": "Konekte"},
    "Create Account": {"es": "Crear cuenta", "zh-CN": "创建账户", "bn": "অ্যাকাউন্ট খুলুন", "ht": "Kreye yon kont"},
    "Good morning, {name}": {
        "es": "Buenos días, {name}",
        "zh-CN": "早上好，{name}",
        "bn": "সুপ্রভাত, {name}",
        "ht": "Bonjou, {name}",
    },
    "Good afternoon, {name}": {
        "es": "Buenas tardes, {name}",
        "zh-CN": "下午好，{name}",
        "bn": "শুভ অপরাহ্ন, {name}",
        "ht": "Bon apremidi, {name}",
    },
    "Good evening, {name}": {
        "es": "Buenas noches, {name}",
        "zh-CN": "晚上好，{name}",
        "bn": "শুভ সন্ধ্যা, {name}",
        "ht": "Bonswa, {name}",
    },
    "Journey progress": {
        "es": "Tu progreso",
        "zh-CN": "旅程进度",
        "bn": "তোমার অগ্রগতি",
        "ht": "Pwogrè ou",
    },
    "Your badges": {
        "es": "Tus insignias",
        "zh-CN": "你的徽章",
        "bn": "তোমার ব্যাজ",
        "ht": "Badj ou yo",
    },
    "{earned} of {total} earned": {
        "es": "{earned} de {total} obtenidas",
        "zh-CN": "已获得 {earned}/{total} 个",
        "bn": "{total}টির মধ্যে {earned}টি অর্জিত",
        "ht": "{earned} sou {total} genyen",
    },
    "Earn badges as you explore, save, and apply.": {
        "es": "Gana insignias mientras exploras, guardas y aplicas.",
        "zh-CN": "在探索、收藏和申请的过程中获得徽章。",
        "bn": "অন্বেষণ, সংরক্ষণ ও আবেদন করার সাথে সাথে ব্যাজ অর্জন করো।",
        "ht": "Genyen badj pandan w ap eksplore, sove epi aplike.",
    },
    "Badge earned: {name}": {
        "es": "Insignia obtenida: {name}",
        "zh-CN": "获得徽章：{name}",
        "bn": "ব্যাজ অর্জিত: {name}",
        "ht": "Ou genyen badj: {name}",
    },
    "Earned": {
        "es": "Obtenida",
        "zh-CN": "已获得",
        "bn": "অর্জিত",
        "ht": "Genyen",
    },
    "Profile Ready": {
        "es": "Perfil listo",
        "zh-CN": "资料已完成",
        "bn": "প্রোফাইল প্রস্তুত",
        "ht": "Pwofil pare",
    },
    "Pathway Finder": {
        "es": "Explorador de caminos",
        "zh-CN": "方向探索者",
        "bn": "পথ সন্ধানী",
        "ht": "Chèchè chemen",
    },
    "Take the major quiz": {
        "es": "Haz el cuestionario de carreras",
        "zh-CN": "完成专业测验",
        "bn": "মেজর কুইজ দাও",
        "ht": "Fè kesyonè sou domèn etid",
    },
    "First Find": {
        "es": "Primer hallazgo",
        "zh-CN": "首次发现",
        "bn": "প্রথম খোঁজ",
        "ht": "Premye dekouvèt",
    },
    "Save your first program": {
        "es": "Guarda tu primer programa",
        "zh-CN": "收藏你的第一个项目",
        "bn": "তোমার প্রথম প্রোগ্রাম সংরক্ষণ করো",
        "ht": "Sove premye pwogram ou",
    },
    "Program Collector": {
        "es": "Coleccionista de programas",
        "zh-CN": "项目收藏家",
        "bn": "প্রোগ্রাম সংগ্রাহক",
        "ht": "Koleksyonè pwogram",
    },
    "Save 5 programs": {
        "es": "Guarda 5 programas",
        "zh-CN": "收藏 5 个项目",
        "bn": "৫টি প্রোগ্রাম সংরক্ষণ করো",
        "ht": "Sove 5 pwogram",
    },
    "College Curious": {
        "es": "Curiosidad universitaria",
        "zh-CN": "大学好奇者",
        "bn": "কলেজ কৌতূহলী",
        "ht": "Kirye pou inivèsite",
    },
    "Save your first college": {
        "es": "Guarda tu primera universidad",
        "zh-CN": "收藏你的第一所大学",
        "bn": "তোমার প্রথম কলেজ সংরক্ষণ করো",
        "ht": "Sove premye inivèsite ou",
    },
    "College List Builder": {
        "es": "Creador de lista universitaria",
        "zh-CN": "大学清单达人",
        "bn": "কলেজ তালিকা নির্মাতা",
        "ht": "Bati lis inivèsite",
    },
    "Save 5 colleges": {
        "es": "Guarda 5 universidades",
        "zh-CN": "收藏 5 所大学",
        "bn": "৫টি কলেজ সংরক্ষণ করো",
        "ht": "Sove 5 inivèsite",
    },
    "Planner": {
        "es": "Planificador",
        "zh-CN": "规划者",
        "bn": "পরিকল্পনাকারী",
        "ht": "Planifikatè",
    },
    "Start planning an application": {
        "es": "Empieza a planear una solicitud",
        "zh-CN": "开始规划一份申请",
        "bn": "একটি আবেদনের পরিকল্পনা শুরু করো",
        "ht": "Kòmanse planifye yon aplikasyon",
    },
    "Application Sent": {
        "es": "Solicitud enviada",
        "zh-CN": "申请已提交",
        "bn": "আবেদন পাঠানো হয়েছে",
        "ht": "Aplikasyon voye",
    },
    "Mark a program as Applied": {
        "es": "Marca un programa como Aplicado",
        "zh-CN": "将一个项目标记为已申请",
        "bn": "একটি প্রোগ্রামকে আবেদন করা হয়েছে হিসেবে চিহ্নিত করো",
        "ht": "Make yon pwogram kòm Aplike",
    },
    "Go-Getter": {
        "es": "Imparable",
        "zh-CN": "行动派",
        "bn": "উদ্যমী",
        "ht": "Moun ki pa janm kanpe",
    },
    "Apply to 3 programs": {
        "es": "Aplica a 3 programas",
        "zh-CN": "申请 3 个项目",
        "bn": "৩টি প্রোগ্রামে আবেদন করো",
        "ht": "Aplike nan 3 pwogram",
    },
    "Accepted!": {
        "es": "¡Aceptado!",
        "zh-CN": "被录取！",
        "bn": "নির্বাচিত!",
        "ht": "Aksepte!",
    },
    "Get accepted to a program": {
        "es": "Logra que te acepten en un programa",
        "zh-CN": "被一个项目录取",
        "bn": "একটি প্রোগ্রামে নির্বাচিত হও",
        "ht": "Jwenn akseptasyon nan yon pwogram",
    },
    "What could I earn?": {
        "es": "¿Cuánto podría ganar?",
        "zh-CN": "我能赚多少？",
        "bn": "আমি কত আয় করতে পারি?",
        "ht": "Konbyen mwen ta ka touche?",
    },
    "Drag the slider through majors to see the careers they lead to and what those jobs pay.": {
        "es": "Mueve el control entre las carreras para ver los trabajos a los que llevan y cuánto pagan.",
        "zh-CN": "拖动滑块浏览不同专业，看看它们通向哪些职业以及这些工作的薪资。",
        "bn": "মেজরগুলোর মধ্যে স্লাইডার টেনে দেখো সেগুলো কোন কোন পেশায় নিয়ে যায় এবং সেই চাকরিতে কত বেতন।",
        "ht": "Glise ba a pou w wè ki karyè chak domèn etid mennen ladan l ak konbyen travay sa yo peye.",
    },
    "Drag to explore majors": {
        "es": "Desliza para explorar carreras",
        "zh-CN": "拖动以浏览专业",
        "bn": "মেজর দেখতে টেনে নাও",
        "ht": "Glise pou w eksplore domèn etid yo",
    },
    "Typical starting pay": {
        "es": "Salario inicial típico",
        "zh-CN": "典型起薪",
        "bn": "সাধারণ শুরুর বেতন",
        "ht": "Salè tipik pou kòmanse",
    },
    "Mid-career pay": {
        "es": "Salario a mitad de carrera",
        "zh-CN": "职业中期薪资",
        "bn": "কর্মজীবনের মাঝামাঝি বেতন",
        "ht": "Salè nan mitan karyè",
    },
    "Experienced pay": {
        "es": "Salario con experiencia",
        "zh-CN": "资深薪资",
        "bn": "অভিজ্ঞ পর্যায়ের বেতন",
        "ht": "Salè ak eksperyans",
    },
    "Careers this major leads to": {
        "es": "Carreras a las que lleva este campo",
        "zh-CN": "这个专业通向的职业",
        "bn": "এই মেজর যে পেশাগুলোর দিকে নিয়ে যায়",
        "ht": "Karyè domèn etid sa a mennen ladan yo",
    },
    "Salary data from the U.S. Bureau of Labor Statistics. Real pay depends on the job, city, and experience.": {
        "es": "Datos salariales de la Oficina de Estadísticas Laborales de EE. UU. El salario real depende del trabajo, la ciudad y la experiencia.",
        "zh-CN": "薪资数据来自美国劳工统计局。实际薪资取决于工作、城市和经验。",
        "bn": "বেতনের তথ্য মার্কিন শ্রম পরিসংখ্যান ব্যুরো থেকে। প্রকৃত বেতন চাকরি, শহর ও অভিজ্ঞতার উপর নির্ভর করে।",
        "ht": "Done sou salè yo soti nan Biwo Estatistik Travay Etazini. Vrè salè a depann de travay la, vil la ak eksperyans.",
    },
    "Application sent! Great work. 🎉": {
        "es": "¡Solicitud enviada! Excelente trabajo. 🎉",
        "zh-CN": "申请已提交！做得好。🎉",
        "bn": "আবেদন পাঠানো হয়েছে! দারুণ কাজ। 🎉",
        "ht": "Aplikasyon voye! Bèl travay. 🎉",
    },
    "You got accepted! Congratulations! 🎉": {
        "es": "¡Te aceptaron! ¡Felicidades! 🎉",
        "zh-CN": "你被录取了！恭喜！🎉",
        "bn": "তুমি নির্বাচিত হয়েছ! অভিনন্দন! 🎉",
        "ht": "Yo aksepte w! Konpliman! 🎉",
    },

    # ---------------- Dashboard ----------------
    "Your STEM Journey": {"es": "Tu camino STEM", "zh-CN": "你的 STEM 之路", "bn": "তোমার STEM যাত্রা", "ht": "Vwayaj STEM ou"},
    "A quick snapshot of where you are right now.": {
        "es": "Un vistazo rápido a dónde estás ahora.",
        "zh-CN": "快速了解你目前的进度。",
        "bn": "তুমি এখন কোথায় আছো তার একটা ছোট্ট চিত্র।",
        "ht": "Yon ti rezime sou kote ou ye kounye a.",
    },
    "Primary Interest": {"es": "Interés principal", "zh-CN": "主要兴趣", "bn": "প্রধান আগ্রহ", "ht": "Enterè prensipal"},
    "Saved Programs": {"es": "Programas guardados", "zh-CN": "已收藏的项目", "bn": "সেভ করা প্রোগ্রাম", "ht": "Pwogram ki sove"},
    "Applications Submitted": {"es": "Solicitudes enviadas", "zh-CN": "已提交的申请", "bn": "জমা দেওয়া আবেদন", "ht": "Aplikasyon ki voye"},
    "Continue Your Journey": {"es": "Continúa tu camino", "zh-CN": "继续你的旅程", "bn": "যাত্রা চালিয়ে যাও", "ht": "Kontinye vwayaj ou"},
    "Choose what you want to work on next.": {
        "es": "Elige en qué quieres trabajar ahora.",
        "zh-CN": "选择你接下来想做的事。",
        "bn": "এরপর কী নিয়ে কাজ করতে চাও তা বেছে নাও।",
        "ht": "Chwazi sa ou vle travay sou li apre.",
    },
    "Explore Your Path": {"es": "Explora tu camino", "zh-CN": "探索你的路径", "bn": "নিজের পথ খুঁজে দেখো", "ht": "Eksplore chemen ou"},
    "Discover majors, careers, salary data, skills, and possible STEM directions.": {
        "es": "Descubre especialidades, carreras, salarios, habilidades y posibles caminos en STEM.",
        "zh-CN": "了解专业、职业、薪资数据、技能，以及可能的 STEM 方向。",
        "bn": "মেজর, ক্যারিয়ার, বেতনের তথ্য, দক্ষতা আর সম্ভাব্য STEM পথ খুঁজে দেখো।",
        "ht": "Dekouvri espesyalite, karyè, salè, konpetans, ak direksyon STEM ou ka pran.",
    },
    "Open My STEM Pathway": {"es": "Abrir mi camino STEM", "zh-CN": "打开我的 STEM 路径", "bn": "আমার STEM পথ খুলুন", "ht": "Louvri chemen STEM mwen"},
    "Discover Colleges": {"es": "Descubre universidades", "zh-CN": "发现大学", "bn": "কলেজ খুঁজুন", "ht": "Dekouvri kolèj"},
    "Answer simple questions and find colleges connected to your interests and preferences.": {
        "es": "Responde preguntas sencillas y encuentra universidades relacionadas con tus intereses y preferencias.",
        "zh-CN": "回答几个简单的问题，找到符合你兴趣和偏好的大学。",
        "bn": "কিছু সহজ প্রশ্নের উত্তর দাও আর তোমার আগ্রহ ও পছন্দের সাথে মেলে এমন কলেজ খুঁজে নাও।",
        "ht": "Reponn kèk kesyon senp epi jwenn kolèj ki mache ak enterè ak preferans ou.",
    },
    "Find College Matches": {"es": "Buscar universidades para ti", "zh-CN": "查找匹配的大学", "bn": "মানানসই কলেজ খুঁজুন", "ht": "Jwenn kolèj ki bon pou ou"},
    "Build Something": {"es": "Crea algo", "zh-CN": "动手做点什么", "bn": "কিছু তৈরি করো", "ht": "Konstwi yon bagay"},
    "Get personalized project ideas based on what you want to create and the tools you have.": {
        "es": "Recibe ideas de proyectos según lo que quieres crear y las herramientas que tienes.",
        "zh-CN": "根据你想做的东西和手头的工具，获得个性化的项目点子。",
        "bn": "তুমি কী বানাতে চাও আর তোমার কাছে কী টুলস আছে, সেই অনুযায়ী প্রজেক্টের আইডিয়া পাও।",
        "ht": "Jwenn ide pwojè dapre sa ou vle kreye ak zouti ou genyen.",
    },
    "Explore Projects": {"es": "Explorar proyectos", "zh-CN": "浏览项目", "bn": "প্রজেক্ট দেখুন", "ht": "Eksplore pwojè"},
    "Find Opportunities": {"es": "Busca oportunidades", "zh-CN": "寻找机会", "bn": "সুযোগ খুঁজুন", "ht": "Jwenn opòtinite"},
    "Discover programs, research, internships, courses, and scholarships.": {
        "es": "Descubre programas, investigación, pasantías, cursos y becas.",
        "zh-CN": "发现项目、科研、实习、课程和奖学金。",
        "bn": "প্রোগ্রাম, গবেষণা, ইন্টার্নশিপ, কোর্স আর বৃত্তি খুঁজে দেখো।",
        "ht": "Dekouvri pwogram, rechèch, estaj, kou, ak bous detid.",
    },
    "Browse Opportunities": {"es": "Ver oportunidades", "zh-CN": "浏览机会", "bn": "সুযোগ দেখুন", "ht": "Gade opòtinite"},
    "Track Applications": {"es": "Sigue tus solicitudes", "zh-CN": "跟踪申请", "bn": "আবেদনের খোঁজ রাখুন", "ht": "Swiv aplikasyon"},
    "Open My Applications": {"es": "Abrir mis solicitudes", "zh-CN": "打开我的申请", "bn": "আমার আবেদন খুলুন", "ht": "Louvri aplikasyon mwen"},
    "Review Your College List": {"es": "Revisa tu lista de universidades", "zh-CN": "查看你的大学清单", "bn": "কলেজের তালিকা দেখো", "ht": "Revize lis kolèj ou"},
    "Open Favorite Colleges": {"es": "Abrir universidades favoritas", "zh-CN": "打开收藏的大学", "bn": "পছন্দের কলেজ খুলুন", "ht": "Louvri kolèj mwen pi renmen"},

    # ---------------- Start here checklist ----------------
    "Your first steps on STEM Pathways NYC": {
        "es": "Tus primeros pasos en STEM Pathways NYC",
        "zh-CN": "你在 STEM Pathways NYC 的第一步",
        "bn": "STEM Pathways NYC-তে তোমার প্রথম ধাপগুলো",
        "ht": "Premye etap ou sou STEM Pathways NYC",
    },
    "{done} of {total} done": {
        "es": "{done} de {total} listos",
        "zh-CN": "已完成 {done}/{total}",
        "bn": "{total}টির মধ্যে {done}টি শেষ",
        "ht": "{done} sou {total} fini",
    },
    "{count} of {target}": {
        "es": "{count} de {target}",
        "zh-CN": "{count}/{target}",
        "bn": "{target}টির মধ্যে {count}টি",
        "ht": "{count} sou {target}",
    },
    "Finish your profile": {"es": "Completa tu perfil", "zh-CN": "完善你的资料", "bn": "প্রোফাইল পূরণ করো", "ht": "Fini pwofil ou"},
    "Add your interests and goals so suggestions fit you.": {
        "es": "Agrega tus intereses y metas para que las sugerencias sean para ti.",
        "zh-CN": "填写你的兴趣和目标，让推荐更适合你。",
        "bn": "তোমার আগ্রহ আর লক্ষ্য যোগ করো, যাতে পরামর্শগুলো তোমার সাথে মেলে।",
        "ht": "Ajoute enterè ak objektif ou pou sijesyon yo mache ak ou.",
    },
    "Find majors that fit you": {"es": "Encuentra especialidades para ti", "zh-CN": "找到适合你的专业", "bn": "তোমার সাথে মানানসই মেজর খুঁজে নাও", "ht": "Jwenn espesyalite ki bon pou ou"},
    "Rate what you care about and see majors and careers that match.": {
        "es": "Califica lo que te importa y ve las especialidades y carreras que van contigo.",
        "zh-CN": "为你在意的方面打分，查看与你匹配的专业和职业。",
        "bn": "তোমার কাছে যা গুরুত্বপূর্ণ তা রেট করো আর মিলে যাওয়া মেজর ও ক্যারিয়ার দেখো।",
        "ht": "Bay nòt pou sa ki enpòtan pou ou epi wè espesyalite ak karyè ki mache avè w.",
    },
    "Save 2 programs": {"es": "Guarda 2 programas", "zh-CN": "收藏 2 个项目", "bn": "২টি প্রোগ্রাম সেভ করো", "ht": "Sove 2 pwogram"},
    "Browse opportunities and save ones you might apply to.": {
        "es": "Mira las oportunidades y guarda las que te interesen para aplicar.",
        "zh-CN": "浏览机会，收藏你可能会申请的项目。",
        "bn": "সুযোগগুলো দেখো আর যেগুলোতে আবেদন করতে পারো সেগুলো সেভ করো।",
        "ht": "Gade opòtinite yo epi sove sa ou ka aplike pou yo.",
    },
    "Save 3 colleges": {"es": "Guarda 3 universidades", "zh-CN": "收藏 3 所大学", "bn": "৩টি কলেজ সেভ করো", "ht": "Sove 3 kolèj"},
    "Match colleges to your major and save the ones you like.": {
        "es": "Busca universidades según tu especialidad y guarda las que te gusten.",
        "zh-CN": "按你的专业匹配大学，并收藏你喜欢的。",
        "bn": "তোমার মেজরের সাথে মেলে এমন কলেজ খুঁজে পছন্দেরগুলো সেভ করো।",
        "ht": "Jwenn kolèj ki mache ak espesyalite ou epi sove sa ou renmen yo.",
    },
    "Plan your first application": {"es": "Planea tu primera solicitud", "zh-CN": "规划你的第一份申请", "bn": "প্রথম আবেদনের পরিকল্পনা করো", "ht": "Planifye premye aplikasyon ou"},
    "Set a status like Planning to Apply and add notes on what is due.": {
        "es": "Marca un estado como «Planeo aplicar» y anota lo que tienes que entregar.",
        "zh-CN": "设置一个状态（例如“计划申请”），并记录需要提交的材料。",
        "bn": "“আবেদন করার পরিকল্পনা” এর মতো একটি অবস্থা ঠিক করো আর কী জমা দিতে হবে তার নোট রাখো।",
        "ht": "Mete yon estati tankou «M ap planifye aplike» epi ekri nòt sou sa ou dwe remèt.",
    },
    "Take the Major Quiz": {"es": "Hacer el test de especialidades", "zh-CN": "做专业测评", "bn": "মেজর কুইজ দাও", "ht": "Fè tès espesyalite a"},
    "Next step: {action}": {
        "es": "Siguiente paso: {action}",
        "zh-CN": "下一步：{action}",
        "bn": "পরের ধাপ: {action}",
        "ht": "Pwochen etap: {action}",
    },
    "Open My Profile": {"es": "Abrir mi perfil", "zh-CN": "打开我的资料", "bn": "আমার প্রোফাইল খুলুন", "ht": "Louvri pwofil mwen"},

    # ---------------- Cost labels ----------------
    "Cost": {"es": "Costo", "zh-CN": "费用", "bn": "খরচ", "ht": "Pri"},
    "All": {"es": "Todos", "zh-CN": "全部", "bn": "সব", "ht": "Tout"},
    "Free": {"es": "Gratis", "zh-CN": "免费", "bn": "বিনামূল্যে", "ht": "Gratis"},
    "Pays a stipend": {"es": "Paga un estipendio", "zh-CN": "提供津贴", "bn": "ভাতা দেয়", "ht": "Peye yon alokasyon"},
    "Costs money": {"es": "Tiene costo", "zh-CN": "需要付费", "bn": "খরচ লাগে", "ht": "Li koute lajan"},
    "Cost not listed": {"es": "Costo no indicado", "zh-CN": "未列出费用", "bn": "খরচ উল্লেখ নেই", "ht": "Pri a pa endike"},
    "Free or pays a stipend": {
        "es": "Gratis o paga un estipendio",
        "zh-CN": "免费或提供津贴",
        "bn": "বিনামূল্যে বা ভাতা দেয়",
        "ht": "Gratis oswa peye yon alokasyon",
    },
    "Financial aid available": {
        "es": "Hay ayuda financiera",
        "zh-CN": "可申请经济资助",
        "bn": "আর্থিক সহায়তা আছে",
        "ht": "Gen èd finansye",
    },

    # ---------------- Homepage (homepage.py) ----------------
    "Main menu": {"es": "Menú principal", "zh-CN": "主菜单", "bn": "মূল মেনু", "ht": "Meni prensipal"},
    "Programs": {"es": "Programas", "zh-CN": "项目", "bn": "প্রোগ্রাম", "ht": "Pwogram"},
    "What is inside": {"es": "Qué incluye", "zh-CN": "网站内容", "bn": "কী কী আছে", "ht": "Sa ki ladan l"},
    "Questions": {"es": "Preguntas", "zh-CN": "常见问题", "bn": "প্রশ্ন", "ht": "Kesyon"},
    "Find STEM programs": {"es": "Encuentra programas STEM", "zh-CN": "找到你符合条件的", "bn": "STEM প্রোগ্রাম খুঁজুন", "ht": "Jwenn pwogram STEM"},
    "you qualify for.": {"es": "para los que calificas.", "zh-CN": "STEM 项目。", "bn": "যেগুলোর জন্য আপনি যোগ্য।", "ht": "ou kalifye pou yo."},
    "Research, internships, summer programs and scholarships for New York City high school students. See who can apply, what it costs, what it pays and when it is due.": {
        "es": "Investigación, pasantías, programas de verano y becas para estudiantes de secundaria de la ciudad de Nueva York. Ve quién puede solicitar, cuánto cuesta, cuánto paga y cuándo vence.",
        "zh-CN": "面向纽约市高中生的科研、实习、暑期项目和奖学金。一眼看清谁能申请、费用多少、有无津贴、何时截止。",
        "bn": "নিউ ইয়র্ক সিটির হাই স্কুল শিক্ষার্থীদের জন্য গবেষণা, ইন্টার্নশিপ, গ্রীষ্মকালীন প্রোগ্রাম ও স্কলারশিপ। দেখুন কে আবেদন করতে পারে, খরচ কত, কত ভাতা দেয় এবং শেষ তারিখ কবে।",
        "ht": "Rechèch, estaj, pwogram ete ak bous detid pou elèv lekòl segondè nan vil Nouyòk. Gade ki moun ki ka aplike, konbyen sa koute, konbyen sa peye ak ki lè dat limit la ye.",
    },
    "Browse programs": {"es": "Ver programas", "zh-CN": "浏览项目", "bn": "প্রোগ্রাম দেখুন", "ht": "Gade pwogram yo"},
    "Create a free account": {"es": "Crear una cuenta gratis", "zh-CN": "免费创建账户", "bn": "বিনামূল্যে অ্যাকাউন্ট খুলুন", "ht": "Kreye yon kont gratis"},
    "Free for students. No account needed to search.": {
        "es": "Gratis para estudiantes. No necesitas cuenta para buscar.",
        "zh-CN": "对学生免费。搜索无需账户。",
        "bn": "শিক্ষার্থীদের জন্য বিনামূল্যে। খুঁজতে অ্যাকাউন্ট লাগে না।",
        "ht": "Gratis pou elèv yo. Ou pa bezwen kont pou chèche.",
    },
    "Program finder": {"es": "Buscador de programas", "zh-CN": "项目查找", "bn": "প্রোগ্রাম খোঁজার টুল", "ht": "Zouti pou chèche pwogram"},
    "Search programs": {"es": "Buscar programas", "zh-CN": "搜索项目", "bn": "প্রোগ্রাম খুঁজুন", "ht": "Chèche pwogram"},
    "Program, school or subject": {"es": "Programa, escuela o materia", "zh-CN": "项目、学校或学科", "bn": "প্রোগ্রাম, স্কুল বা বিষয়", "ht": "Pwogram, lekòl oswa matyè"},
    "programs": {"es": "programas", "zh-CN": "个项目", "bn": "টি প্রোগ্রাম", "ht": "pwogram"},
    "Your grade": {"es": "Tu grado", "zh-CN": "你的年级", "bn": "আপনার গ্রেড", "ht": "Klas ou"},
    "Any grade": {"es": "Cualquier grado", "zh-CN": "任何年级", "bn": "যেকোনো গ্রেড", "ht": "Tout klas"},
    "Filters": {"es": "Filtros", "zh-CN": "筛选", "bn": "ফিল্টার", "ht": "Filtè"},
    "Open now": {"es": "Abierto ahora", "zh-CN": "现在开放", "bn": "এখন খোলা", "ht": "Louvri kounye a"},
    "NYC only": {"es": "Solo NYC", "zh-CN": "仅限纽约市", "bn": "শুধু NYC", "ht": "NYC sèlman"},
    "Virtual": {"es": "Virtual", "zh-CN": "线上", "bn": "অনলাইন", "ht": "Sou entènèt"},
    "Program": {"es": "Programa", "zh-CN": "项目", "bn": "প্রোগ্রাম", "ht": "Pwogram"},
    "Who can apply": {"es": "Quién puede solicitar", "zh-CN": "谁可以申请", "bn": "কে আবেদন করতে পারে", "ht": "Ki moun ki ka aplike"},
    "Stipend": {"es": "Estipendio", "zh-CN": "津贴", "bn": "ভাতা", "ht": "Alokasyon"},
    "No programs match all of these filters.": {
        "es": "Ningún programa coincide con todos estos filtros.",
        "zh-CN": "没有符合所有这些筛选条件的项目。",
        "bn": "এই সব ফিল্টারের সাথে মেলে এমন কোনো প্রোগ্রাম নেই।",
        "ht": "Pa gen pwogram ki koresponn ak tout filtè sa yo.",
    },
    "Clear filters": {"es": "Quitar filtros", "zh-CN": "清除筛选", "bn": "ফিল্টার মুছুন", "ht": "Efase filtè yo"},
    "Showing": {"es": "Mostrando", "zh-CN": "显示", "bn": "দেখানো হচ্ছে", "ht": "Montre"},
    "of": {"es": "de", "zh-CN": "/ 共", "bn": "/", "ht": "sou"},
    "See them all with a free account": {"es": "Míralos todos con una cuenta gratis", "zh-CN": "创建免费账户查看全部", "bn": "বিনামূল্যের অ্যাকাউন্টে সব দেখুন", "ht": "Gade yo tout ak yon kont gratis"},
    "The list includes programs at": {"es": "La lista incluye programas en", "zh-CN": "列表中的项目来自", "bn": "তালিকায় যেসব জায়গার প্রোগ্রাম আছে", "ht": "Lis la gen pwogram nan"},
    "Keep your whole plan in one place.": {
        "es": "Ten todo tu plan en un solo lugar.",
        "zh-CN": "把整个计划放在一个地方。",
        "bn": "আপনার পুরো পরিকল্পনা এক জায়গায় রাখুন।",
        "ht": "Kenbe tout plan ou nan yon sèl kote.",
    },
    "{colleges} colleges, {careers} careers and {majors} majors are here too.": {
        "es": "También hay {colleges} universidades, {careers} carreras profesionales y {majors} especialidades.",
        "zh-CN": "这里还有 {colleges} 所大学、{careers} 种职业和 {majors} 个专业。",
        "bn": "এখানে আরও আছে {colleges} কলেজ, {careers} ক্যারিয়ার ও {majors} মেজর।",
        "ht": "Gen {colleges} kolèj, {careers} karyè ak {majors} espesyalite isit la tou.",
    },
    "See when everything is due": {"es": "Ve cuándo vence todo", "zh-CN": "查看所有截止时间", "bn": "সবকিছুর শেষ তারিখ দেখুন", "ht": "Wè dat limit tout bagay"},
    "Each dot is a program with a posted deadline. Add any date to your calendar in one tap.": {
        "es": "Cada punto es un programa con fecha límite publicada. Agrega cualquier fecha a tu calendario con un toque.",
        "zh-CN": "每个圆点代表一个已公布截止日期的项目。点一下即可把日期加入你的日历。",
        "bn": "প্রতিটি বিন্দু একটি প্রোগ্রাম যার শেষ তারিখ জানানো হয়েছে। এক ট্যাপে যেকোনো তারিখ আপনার ক্যালেন্ডারে যোগ করুন।",
        "ht": "Chak pwen se yon pwogram ki gen dat limit li pibliye. Mete nenpòt dat nan kalandriye ou ak yon sèl tap.",
    },
    "Within 7 days": {"es": "En 7 días", "zh-CN": "7 天内", "bn": "৭ দিনের মধ্যে", "ht": "Nan 7 jou"},
    "Within 30 days": {"es": "En 30 días", "zh-CN": "30 天内", "bn": "৩০ দিনের মধ্যে", "ht": "Nan 30 jou"},
    "Later": {"es": "Más adelante", "zh-CN": "更晚", "bn": "পরে", "ht": "Pita"},
    "Track every application": {"es": "Sigue cada solicitud", "zh-CN": "跟踪每一份申请", "bn": "প্রতিটি আবেদনের খোঁজ রাখুন", "ht": "Swiv chak aplikasyon"},
    "Set a status for each program and keep notes on essays, recommendations and next steps.": {
        "es": "Marca el estado de cada programa y toma notas sobre ensayos, cartas de recomendación y próximos pasos.",
        "zh-CN": "为每个项目设置状态，并记录文书、推荐信和下一步。",
        "bn": "প্রতিটি প্রোগ্রামের অবস্থা ঠিক করুন, আর রচনা, সুপারিশপত্র ও পরের ধাপের নোট রাখুন।",
        "ht": "Mete yon estati pou chak pwogram epi pran nòt sou redaksyon, lèt rekòmandasyon ak pwochen etap yo.",
    },
    "Saved": {"es": "Guardado", "zh-CN": "已收藏", "bn": "সেভ করা", "ht": "Sove"},
    "Planning": {"es": "Plan", "zh-CN": "计划中", "bn": "পরিকল্পনা", "ht": "Planifye"},
    "Applying": {"es": "En curso", "zh-CN": "申请中", "bn": "আবেদন চলছে", "ht": "Ap aplike"},
    "Applied": {"es": "Enviado", "zh-CN": "已申请", "bn": "আবেদন করা", "ht": "Aplike"},
    "Decision": {"es": "Decisión", "zh-CN": "结果", "bn": "সিদ্ধান্ত", "ht": "Desizyon"},
    "See what a major pays": {"es": "Ve cuánto paga una especialidad", "zh-CN": "查看专业的薪资", "bn": "একটি মেজরে কত আয় হয় দেখুন", "ht": "Wè konbyen yon espesyalite peye"},
    "Rate what you like. Get majors that fit, the jobs they lead to and the median pay for each job.": {
        "es": "Califica lo que te gusta. Recibe especialidades que te queden bien, los trabajos a los que llevan y el salario mediano de cada uno.",
        "zh-CN": "为你喜欢的内容打分，获得适合你的专业、对应的工作以及每份工作的中位薪资。",
        "bn": "আপনার যা ভালো লাগে তা রেট করুন। মানানসই মেজর, সেগুলোর চাকরি আর প্রতিটি চাকরির মাঝামাঝি বেতন দেখুন।",
        "ht": "Bay nòt pou sa ou renmen. Jwenn espesyalite ki bon pou ou, travay yo mennen ladan yo ak salè medyàn chak travay.",
    },
    "Compare colleges by major": {"es": "Compara universidades por especialidad", "zh-CN": "按专业比较大学", "bn": "মেজর অনুযায়ী কলেজ তুলনা করুন", "ht": "Konpare kolèj selon espesyalite"},
    "Pick up to three majors. Colleges are ranked by how strong they are in those majors.": {
        "es": "Elige hasta tres especialidades. Las universidades se ordenan según lo fuertes que son en ellas.",
        "zh-CN": "最多选择三个专业。大学按这些专业的实力排名。",
        "bn": "সর্বোচ্চ তিনটি মেজর বেছে নিন। সেই মেজরগুলোতে কলেজ কতটা ভালো, সেই অনুযায়ী সাজানো হয়।",
        "ht": "Chwazi jiska twa espesyalite. Kolèj yo klase selon jan yo fò nan espesyalite sa yo.",
    },
    "College": {"es": "Universidad", "zh-CN": "大学", "bn": "কলেজ", "ht": "Kolèj"},
    "Admitted": {"es": "Admitidos", "zh-CN": "录取率", "bn": "ভর্তির হার", "ht": "Admèt"},
    "Average net price": {"es": "Precio neto promedio", "zh-CN": "平均净价", "bn": "গড় নিট খরচ", "ht": "Pri nèt mwayen"},
    "Is it free?": {"es": "¿Es gratis?", "zh-CN": "免费吗？", "bn": "এটা কি বিনামূল্যে?", "ht": "Èske li gratis?"},
    "Yes. The site is free for students. Some programs charge a fee, and each listing shows the cost.": {
        "es": "Sí. El sitio es gratis para estudiantes. Algunos programas cobran, y cada ficha muestra el costo.",
        "zh-CN": "是的。本网站对学生免费。有些项目收费，每个条目都会标明费用。",
        "bn": "হ্যাঁ। সাইটটি শিক্ষার্থীদের জন্য বিনামূল্যে। কিছু প্রোগ্রামে ফি লাগে, আর প্রতিটির পাশে খরচ দেখানো আছে।",
        "ht": "Wi. Sit la gratis pou elèv yo. Gen pwogram ki mande lajan, epi chak fich montre pri a.",
    },
    "Who is it for?": {"es": "¿Para quién es?", "zh-CN": "适合谁用？", "bn": "এটা কাদের জন্য?", "ht": "Pou ki moun li ye?"},
    "New York City high school students in grades 9 to 12, and the parents and counselors who help them.": {
        "es": "Para estudiantes de secundaria de la ciudad de Nueva York, de 9.º a 12.º grado, y para los padres y consejeros que los ayudan.",
        "zh-CN": "纽约市 9 至 12 年级的高中生，以及帮助他们的家长和辅导老师。",
        "bn": "নিউ ইয়র্ক সিটির ৯ম থেকে ১২শ গ্রেডের শিক্ষার্থী, এবং তাদের সাহায্য করা অভিভাবক ও কাউন্সেলরদের জন্য।",
        "ht": "Pou elèv lekòl segondè nan vil Nouyòk, 9yèm rive 12yèm ane, ak paran ak konseye k ap ede yo.",
    },
    "Do I need an account?": {"es": "¿Necesito una cuenta?", "zh-CN": "需要账户吗？", "bn": "অ্যাকাউন্ট কি লাগবে?", "ht": "Èske mwen bezwen yon kont?"},
    "Not to search on this page. A free account opens every listing and saves your programs, deadlines and notes.": {
        "es": "No para buscar en esta página. Una cuenta gratis abre todas las fichas y guarda tus programas, fechas límite y notas.",
        "zh-CN": "在本页搜索不需要。免费账户可查看所有条目，并保存你的项目、截止日期和笔记。",
        "bn": "এই পাতায় খুঁজতে লাগে না। বিনামূল্যের অ্যাকাউন্টে সব প্রোগ্রামের বিস্তারিত দেখা যায়, আর আপনার প্রোগ্রাম, শেষ তারিখ ও নোট সেভ থাকে।",
        "ht": "Non, pa pou chèche sou paj sa a. Yon kont gratis louvri tout fich yo epi li sove pwogram, dat limit ak nòt ou yo.",
    },
    "Where do the dates come from?": {"es": "¿De dónde vienen las fechas?", "zh-CN": "日期从哪里来？", "bn": "তারিখগুলো কোথা থেকে আসে?", "ht": "Ki kote dat yo soti?"},
    "From each program's official page. Programs change their dates, so check the official site before you apply.": {
        "es": "De la página oficial de cada programa. Los programas cambian sus fechas, así que revisa el sitio oficial antes de enviar tu solicitud.",
        "zh-CN": "来自每个项目的官方页面。项目会更改日期，申请前请查看官网。",
        "bn": "প্রতিটি প্রোগ্রামের অফিশিয়াল পাতা থেকে। প্রোগ্রামগুলো তারিখ বদলায়, তাই আবেদনের আগে অফিশিয়াল সাইট দেখে নিন।",
        "ht": "Nan paj ofisyèl chak pwogram. Pwogram yo konn chanje dat yo, kidonk gade sit ofisyèl la anvan ou aplike.",
    },
    "What do the stars mean?": {"es": "¿Qué significan las estrellas?", "zh-CN": "星级代表什么？", "bn": "তারাগুলোর মানে কী?", "ht": "Kisa zetwal yo vle di?"},
    "How hard a program is to get into. Five stars is the hardest. Some acceptance rates are estimates, and those are marked.": {
        "es": "Lo difícil que es entrar a un programa. Cinco estrellas es lo más difícil. Algunas tasas de admisión son estimadas y están marcadas.",
        "zh-CN": "表示项目的录取难度。五颗星最难。有些录取率是估计值，已作标注。",
        "bn": "একটি প্রোগ্রামে সুযোগ পাওয়া কতটা কঠিন। পাঁচ তারা সবচেয়ে কঠিন। কিছু ভর্তির হার আনুমানিক, সেগুলো চিহ্নিত আছে।",
        "ht": "Konbyen li difisil pou antre nan yon pwogram. Senk zetwal se pi difisil la. Gen kèk to admisyon ki se estimasyon, epi yo make.",
    },
    "Save what you find.": {"es": "Guarda lo que encuentres.", "zh-CN": "收藏你找到的项目。", "bn": "যা খুঁজে পান, সেভ করে রাখুন।", "ht": "Sove sa ou jwenn."},
    "A free account keeps your programs, deadlines and notes together.": {
        "es": "Una cuenta gratis guarda juntos tus programas, fechas límite y notas.",
        "zh-CN": "免费账户把你的项目、截止日期和笔记放在一起。",
        "bn": "বিনামূল্যের অ্যাকাউন্টে আপনার প্রোগ্রাম, শেষ তারিখ ও নোট একসাথে থাকে।",
        "ht": "Yon kont gratis kenbe pwogram, dat limit ak nòt ou yo ansanm.",
    },
    "Add your grade and borough": {"es": "Agrega tu grado y distrito", "zh-CN": "填写年级和所在行政区", "bn": "আপনার গ্রেড ও বরো যোগ করুন", "ht": "Mete klas ou ak borough kote ou rete"},
    "Save the programs open to you": {
        "es": "Guarda los programas que puedes solicitar",
        "zh-CN": "收藏你可以申请的项目",
        "bn": "যেসব প্রোগ্রামে আবেদন করতে পারবেন সেগুলো সেভ করুন",
        "ht": "Sove pwogram ou ka aplike pou yo",
    },
    "Apply before each one is due": {"es": "Solicita antes de cada fecha límite", "zh-CN": "在截止前提交申请", "bn": "শেষ তারিখের আগে আবেদন করুন", "ht": "Aplike anvan chak dat limit"},
    "Free for New York City high school students. Dates and rules can change, so confirm them on each program's official site.": {
        "es": "Gratis para estudiantes de secundaria de la ciudad de Nueva York. Las fechas y las reglas pueden cambiar; confírmalas en el sitio oficial de cada programa.",
        "zh-CN": "对纽约市高中生免费。日期和规则可能会变，请以各项目官网为准。",
        "bn": "নিউ ইয়র্ক সিটির হাই স্কুল শিক্ষার্থীদের জন্য বিনামূল্যে। তারিখ ও নিয়ম বদলাতে পারে, তাই প্রতিটি প্রোগ্রামের অফিশিয়াল সাইটে দেখে নিন।",
        "ht": "Gratis pou elèv lekòl segondè nan vil Nouyòk. Dat ak règ yo ka chanje, kidonk verifye yo sou sit ofisyèl chak pwogram.",
    },

    # ---------------- Dashboard search ----------------
    "Search for a program, or pick up where you left off.": {
        "es": "Busca un programa o sigue donde lo dejaste.",
        "zh-CN": "搜索项目，或从上次的地方继续。",
        "bn": "একটি প্রোগ্রাম খুঁজুন, অথবা যেখানে থেমেছিলেন সেখান থেকে শুরু করুন।",
        "ht": "Chèche yon pwogram, oswa kontinye kote ou te rete a.",
    },
    "Due soon and open to you": {"es": "Vencen pronto y puedes solicitar", "zh-CN": "即将截止且你可以申请", "bn": "শেষ তারিখ কাছে, আপনি আবেদন করতে পারেন", "ht": "Dat limit yo pre epi ou ka aplike"},
}


def translate(text, lang, **values):
    """Return text in lang, falling back to English. Fills {placeholders}."""

    lang = normalize_language(lang)
    english = str(text)
    if lang == DEFAULT_LANGUAGE:
        result = english
    else:
        result = STRINGS.get(english, {}).get(lang) or english
    if values:
        try:
            result = result.format(**values)
        except (KeyError, IndexError, ValueError):
            result = english.format(**values)
    return result


def missing_translations():
    """List (key, lang) pairs with no translation. Used by tests."""

    missing = []
    for key, entries in STRINGS.items():
        for lang in LANGUAGES:
            if lang == DEFAULT_LANGUAGE:
                continue
            if not str(entries.get(lang) or "").strip():
                missing.append((key, lang))
    return missing
