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

    # ---------------- Landing page ----------------
    "Sign In": {"es": "Iniciar sesión", "zh-CN": "登录", "bn": "সাইন ইন", "ht": "Konekte"},
    "Create Account": {"es": "Crear cuenta", "zh-CN": "创建账户", "bn": "অ্যাকাউন্ট খুলুন", "ht": "Kreye yon kont"},
    "Built for NYC high school students": {
        "es": "Hecho para estudiantes de secundaria de NYC",
        "zh-CN": "专为纽约市高中生打造",
        "bn": "নিউ ইয়র্ক সিটির হাই স্কুল শিক্ষার্থীদের জন্য তৈরি",
        "ht": "Fèt pou elèv lekòl segondè NYC",
    },
    "Your pathway to what's next in STEM.": {
        "es": "Tu camino hacia lo que sigue en STEM.",
        "zh-CN": "通往 STEM 未来的道路。",
        "bn": "STEM-এ তোমার পরের ধাপের পথ।",
        "ht": "Chemen ou pou pwochen etap ou nan STEM.",
    },
    "Discover": {"es": "Descubre", "zh-CN": "发现", "bn": "খুঁজে নাও", "ht": "Dekouvri"},
    "research, colleges, and careers.": {
        "es": "investigación, universidades y carreras.",
        "zh-CN": "科研、大学和职业。",
        "bn": "গবেষণা, কলেজ আর ক্যারিয়ার।",
        "ht": "rechèch, kolèj, ak karyè.",
    },
    "STEM Pathways NYC helps New York City high school students find real opportunities, compare colleges, and build a personalized STEM pathway—from first interests to concrete next steps.": {
        "es": "STEM Pathways NYC ayuda a los estudiantes de secundaria de la ciudad de Nueva York a encontrar oportunidades reales, comparar universidades y crear un camino STEM personalizado, desde sus primeros intereses hasta los próximos pasos concretos.",
        "zh-CN": "STEM Pathways NYC 帮助纽约市高中生寻找真实的机会、比较大学，并规划个性化的 STEM 路径，从最初的兴趣到具体的下一步。",
        "bn": "STEM Pathways NYC নিউ ইয়র্ক সিটির হাই স্কুল শিক্ষার্থীদের আসল সুযোগ খুঁজে পেতে, কলেজ তুলনা করতে এবং নিজের মতো একটি STEM পথ তৈরি করতে সাহায্য করে, প্রথম আগ্রহ থেকে পরের নির্দিষ্ট ধাপ পর্যন্ত।",
        "ht": "STEM Pathways NYC ede elèv lekòl segondè Nouyòk jwenn vrè opòtinite, konpare kolèj, epi bati yon chemen STEM pa yo, depi premye enterè yo rive nan pwochen etap konkrè yo.",
    },
    "Explore Opportunities": {"es": "Explorar oportunidades", "zh-CN": "浏览机会", "bn": "সুযোগ দেখুন", "ht": "Eksplore opòtinite"},
    "Sign In / Create Account": {
        "es": "Iniciar sesión / Crear cuenta",
        "zh-CN": "登录 / 创建账户",
        "bn": "সাইন ইন / অ্যাকাউন্ট খুলুন",
        "ht": "Konekte / Kreye yon kont",
    },
    "Colleges": {"es": "Universidades", "zh-CN": "大学", "bn": "কলেজ", "ht": "Kolèj"},
    "Career Paths": {"es": "Carreras profesionales", "zh-CN": "职业方向", "bn": "ক্যারিয়ারের পথ", "ht": "Chemen karyè"},
    "Majors Represented": {"es": "Especialidades", "zh-CN": "专业", "bn": "মেজর", "ht": "Espesyalite"},
    "Counts come from the live opportunity, college, and career data in this app and update as listings change.": {
        "es": "Los números vienen de los datos actuales de oportunidades, universidades y carreras de esta aplicación, y cambian cuando cambian las listas.",
        "zh-CN": "这些数字来自本网站当前的机会、大学和职业数据，并会随列表更新而变化。",
        "bn": "এই সংখ্যাগুলো এই সাইটের সুযোগ, কলেজ ও ক্যারিয়ারের বর্তমান তথ্য থেকে আসে এবং তালিকা বদলালে বদলায়।",
        "ht": "Chif sa yo soti nan done opòtinite, kolèj, ak karyè ki nan sit la kounye a, epi yo chanje lè lis yo chanje.",
    },
    "A few of the programs you can find here": {
        "es": "Algunos de los programas que puedes encontrar aquí",
        "zh-CN": "你可以在这里找到的部分项目",
        "bn": "এখানে তুমি যে প্রোগ্রামগুলো খুঁজে পাবে তার কয়েকটি",
        "ht": "Kèk nan pwogram ou ka jwenn isit la",
    },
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
    "Built by a student, for students": {
        "es": "Creado por un estudiante, para estudiantes",
        "zh-CN": "由学生打造，为学生服务",
        "bn": "একজন শিক্ষার্থীর তৈরি, শিক্ষার্থীদের জন্য",
        "ht": "Yon elèv ki fè l, pou elèv yo",
    },
    "Why STEM Pathways NYC exists": {
        "es": "Por qué existe STEM Pathways NYC",
        "zh-CN": "为什么会有 STEM Pathways NYC",
        "bn": "STEM Pathways NYC কেন তৈরি হলো",
        "ht": "Poukisa STEM Pathways NYC egziste",
    },
    "Did a program you found here? Share your story:": {
        "es": "¿Hiciste un programa que encontraste aquí? Comparte tu historia:",
        "zh-CN": "参加过在这里找到的项目吗？分享你的故事：",
        "bn": "এখানে পাওয়া কোনো প্রোগ্রামে অংশ নিয়েছ? তোমার গল্প জানাও:",
        "ht": "Ou te fè yon pwogram ou jwenn isit la? Pataje istwa ou:",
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
    "Everything you need to explore STEM with confidence": {
        "es": "Todo lo que necesitas para explorar STEM con confianza",
        "zh-CN": "自信探索 STEM 所需的一切",
        "bn": "আত্মবিশ্বাসের সাথে STEM খুঁজে দেখতে যা যা দরকার",
        "ht": "Tout sa ou bezwen pou eksplore STEM avèk konfyans",
    },
    "Start with opportunities, colleges, and a path that fits how you learn—then sign in when you are ready to save your progress.": {
        "es": "Empieza con oportunidades, universidades y un camino que se adapte a tu forma de aprender. Luego inicia sesión cuando quieras guardar tu progreso.",
        "zh-CN": "先浏览机会、大学和适合你学习方式的路径，准备好保存进度时再登录。",
        "bn": "সুযোগ, কলেজ আর তোমার শেখার ধরনের সাথে মেলে এমন পথ দিয়ে শুরু করো, তারপর অগ্রগতি সেভ করতে চাইলে সাইন ইন করো।",
        "ht": "Kòmanse ak opòtinite, kolèj, ak yon chemen ki mache ak fason ou aprann. Apre sa, konekte lè ou pare pou sove pwogrè ou.",
    },
    "Discover Opportunities": {"es": "Descubre oportunidades", "zh-CN": "发现机会", "bn": "সুযোগ খুঁজুন", "ht": "Dekouvri opòtinite"},
    "Browse research programs, internships, scholarships, and STEM experiences available to students across New York City.": {
        "es": "Explora programas de investigación, pasantías, becas y experiencias STEM para estudiantes de toda la ciudad de Nueva York.",
        "zh-CN": "浏览面向全纽约市学生的科研项目、实习、奖学金和 STEM 活动。",
        "bn": "নিউ ইয়র্ক সিটির শিক্ষার্থীদের জন্য গবেষণা প্রোগ্রাম, ইন্টার্নশিপ, বৃত্তি ও STEM অভিজ্ঞতা দেখুন।",
        "ht": "Gade pwogram rechèch, estaj, bous detid, ak eksperyans STEM ki disponib pou elèv nan tout vil Nouyòk.",
    },
    "Compare Colleges": {"es": "Compara universidades", "zh-CN": "比较大学", "bn": "কলেজ তুলনা করুন", "ht": "Konpare kolèj"},
    "Explore colleges with clear admissions context, costs where available, and matches tied to your interests and goals.": {
        "es": "Explora universidades con información clara sobre admisiones, costos cuando están disponibles y sugerencias según tus intereses y metas.",
        "zh-CN": "浏览大学，了解清晰的录取信息、可查到的费用，以及与你的兴趣和目标相符的推荐。",
        "bn": "ভর্তির পরিষ্কার তথ্য, পাওয়া গেলে খরচ, আর তোমার আগ্রহ ও লক্ষ্যের সাথে মেলে এমন কলেজ দেখুন।",
        "ht": "Gade kolèj ak enfòmasyon klè sou admisyon, pri lè yo disponib, ak rekòmandasyon ki mache ak enterè ak objektif ou.",
    },
    "Build Your Path": {"es": "Crea tu camino", "zh-CN": "规划你的路径", "bn": "নিজের পথ তৈরি করুন", "ht": "Bati chemen ou"},
    "Connect interests, projects, applications, and next steps into one student-friendly STEM pathway you can keep updating.": {
        "es": "Une tus intereses, proyectos, solicitudes y próximos pasos en un solo camino STEM fácil de usar que puedes seguir actualizando.",
        "zh-CN": "把兴趣、项目、申请和下一步整合成一条简单易用、可随时更新的 STEM 路径。",
        "bn": "আগ্রহ, প্রজেক্ট, আবেদন আর পরের ধাপগুলো এক জায়গায় এনে সহজ একটি STEM পথ তৈরি করুন, যা সবসময় আপডেট করা যায়।",
        "ht": "Mete enterè, pwojè, aplikasyon, ak pwochen etap ou ansanm nan yon sèl chemen STEM ki fasil pou itilize epi ou ka toujou mete ajou.",
    },
    "Find Your Major": {"es": "Encuentra tu especialidad", "zh-CN": "找到你的专业", "bn": "নিজের মেজর খুঁজুন", "ht": "Jwenn espesyalite ou"},
    "Rate what you care about most and get major suggestions that fit, with the careers and colleges that go with them.": {
        "es": "Califica lo que más te importa y recibe sugerencias de especialidades que te queden bien, con las carreras y universidades relacionadas.",
        "zh-CN": "为你最在意的方面打分，获得适合你的专业推荐，以及相关的职业和大学。",
        "bn": "তোমার কাছে যা সবচেয়ে গুরুত্বপূর্ণ তা রেট করো, আর মানানসই মেজরের পরামর্শ পাও, সাথে সংশ্লিষ্ট ক্যারিয়ার ও কলেজ।",
        "ht": "Bay nòt pou sa ki pi enpòtan pou ou, epi resevwa sijesyon espesyalite ki bon pou ou, ansanm ak karyè ak kolèj ki mache avè yo.",
    },
    "Never Miss a Deadline": {"es": "No te pierdas ninguna fecha límite", "zh-CN": "不错过任何截止日期", "bn": "কোনো শেষ তারিখ মিস করবেন না", "ht": "Pa janm rate yon dat limit"},
    "See every program deadline on one calendar, so you know what is due this month and what is coming next.": {
        "es": "Ve todas las fechas límite en un solo calendario para saber qué vence este mes y qué viene después.",
        "zh-CN": "在一个日历上查看所有项目的截止日期，清楚本月要交什么、接下来有什么。",
        "bn": "সব প্রোগ্রামের শেষ তারিখ এক ক্যালেন্ডারে দেখুন, যাতে জানেন এই মাসে কী জমা দিতে হবে আর এরপর কী আসছে।",
        "ht": "Wè tout dat limit pwogram yo sou yon sèl kalandriye, pou ou konnen sa ki dwe fèt mwa sa a ak sa k ap vini apre.",
    },
    "Track Your Applications": {"es": "Sigue tus solicitudes", "zh-CN": "跟踪你的申请", "bn": "আবেদনের খোঁজ রাখুন", "ht": "Swiv aplikasyon ou yo"},
    "Save programs, set a status for each one, and keep notes on essays, recommendations, and next steps.": {
        "es": "Guarda programas, marca el estado de cada uno y toma notas sobre ensayos, cartas de recomendación y próximos pasos.",
        "zh-CN": "收藏项目，为每个项目设置状态，并记录文书、推荐信和下一步的笔记。",
        "bn": "প্রোগ্রাম সেভ করুন, প্রতিটির অবস্থা ঠিক করুন, আর রচনা, সুপারিশপত্র ও পরের ধাপের নোট রাখুন।",
        "ht": "Sove pwogram, mete yon estati pou chak, epi pran nòt sou redaksyon, lèt rekòmandasyon, ak pwochen etap yo.",
    },
    "Sign in to personalize your pathway": {
        "es": "Inicia sesión para personalizar tu camino",
        "zh-CN": "登录以获得个性化路径",
        "bn": "নিজের পথ সাজাতে সাইন ইন করুন",
        "ht": "Konekte pou fè chemen ou pa ou",
    },
    "Use Google or email to save programs, track applications, build a college list, and keep your STEM progress in one place.": {
        "es": "Usa Google o tu correo para guardar programas, seguir tus solicitudes, hacer tu lista de universidades y tener todo tu progreso STEM en un solo lugar.",
        "zh-CN": "使用 Google 或电子邮件登录，收藏项目、跟踪申请、建立大学清单，把你的 STEM 进度集中在一个地方。",
        "bn": "Google বা ইমেইল দিয়ে প্রোগ্রাম সেভ করুন, আবেদনের খোঁজ রাখুন, কলেজের তালিকা বানান, আর আপনার STEM অগ্রগতি এক জায়গায় রাখুন।",
        "ht": "Sèvi ak Google oswa imèl pou sove pwogram, swiv aplikasyon, fè lis kolèj ou, epi kenbe tout pwogrè STEM ou nan yon sèl kote.",
    },

    # ---------------- Dashboard ----------------
    "Your personalized STEM workspace": {
        "es": "Tu espacio STEM personalizado",
        "zh-CN": "你的个性化 STEM 空间",
        "bn": "তোমার নিজের STEM কাজের জায়গা",
        "ht": "Espas STEM pa ou",
    },
    "Welcome back, {name}": {
        "es": "Bienvenido de nuevo, {name}",
        "zh-CN": "欢迎回来，{name}",
        "bn": "আবার স্বাগতম, {name}",
        "ht": "Byenvini ankò, {name}",
    },
    "Explore careers, discover colleges and opportunities, build projects, and keep your STEM journey organized in one place.": {
        "es": "Explora carreras, descubre universidades y oportunidades, crea proyectos y mantén tu camino STEM organizado en un solo lugar.",
        "zh-CN": "探索职业、发现大学和机会、动手做项目，并把你的 STEM 之路集中整理在一个地方。",
        "bn": "ক্যারিয়ার খুঁজুন, কলেজ ও সুযোগ দেখুন, প্রজেক্ট বানান, আর আপনার STEM যাত্রা এক জায়গায় গুছিয়ে রাখুন।",
        "ht": "Eksplore karyè, dekouvri kolèj ak opòtinite, fè pwojè, epi kenbe chemen STEM ou òganize nan yon sèl kote.",
    },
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
    "Start here": {"es": "Empieza aquí", "zh-CN": "从这里开始", "bn": "এখান থেকে শুরু করো", "ht": "Kòmanse la a"},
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
