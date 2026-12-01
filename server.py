# -*- coding: utf-8 -*-
"""
Kunlik Yangiliklar (News) Tizimi - REST API & Web Server
Muallif: Professional Web Developer
Texnologiya: Python 3 Standard Library (http.server, sqlite3, json)
Port: 8080 (yoki 8000)
"""

import os
import sys
import json
import sqlite3
import mimetypes
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
DB_FILE = os.path.join(BASE_DIR, "news.db")
PORT = int(os.environ.get("PORT",8080))

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Ma'lumotlar bazasini yaratish va boshlang'ich ma'lumotlar bilan to'ldirish"""
    conn = get_db()
    cur = conn.cursor()

    # Kategoriya jadvali
    cur.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        slug TEXT UNIQUE NOT NULL,
        icon TEXT NOT NULL,
        color TEXT NOT NULL
    )
    """)

    # Yangiliklar jadvali
    cur.execute("""
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        summary TEXT NOT NULL,
        content TEXT NOT NULL,
        category_slug TEXT NOT NULL,
        image_url TEXT NOT NULL,
        author TEXT NOT NULL,
        views_count INTEGER DEFAULT 0,
        likes_count INTEGER DEFAULT 0,
        is_breaking INTEGER DEFAULT 0,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        FOREIGN KEY(category_slug) REFERENCES categories(slug)
    )
    """)

    # Sharhlar jadvali
    cur.execute("""
    CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        article_id INTEGER NOT NULL,
        author_name TEXT NOT NULL,
        comment_text TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(article_id) REFERENCES articles(id) ON DELETE CASCADE
    )
    """)

    # Kategoriyalarni tekshirish va to'ldirish
    cur.execute("SELECT COUNT(*) FROM categories")
    if cur.fetchone()[0] == 0:
        categories = [
            ("Texnologiya & AI", "texnologiya", "cpu", "#87A7D0"),
            ("O‘zbekiston", "uzbekiston", "map-pin", "#C18DB4"),
            ("Jahon xabarlari", "dunyo", "globe", "#27425D"),
            ("Iqtisodiyot & Biznes", "iqtisodiyot", "trending-up", "#E2CAD8"),
            ("Sport olami", "sport", "award", "#0E1B48"),
            ("Ilm-fan & Ekologiya", "fan", "zap", "#87A7D0")
        ]
        cur.executemany("INSERT INTO categories (name, slug, icon, color) VALUES (?, ?, ?, ?)", categories)

    # Yangiliklarni tekshirish va boshlang'ich maqolalar bilan boyitish
    cur.execute("SELECT COUNT(*) FROM articles")
    if cur.fetchone()[0] == 0:
        articles = [
            (
                "O‘zbekistonda yangi avlod sun’iy intellekt klasteri va superkompyuter markazi ishga tushirildi",
                "Toshkent IT Park hududida Markaziy Osiyodagi eng yirik sun’iy intellekt ma’lumotlar markazi rasman faoliyatini boshladi. Markaz sekundiga 10 petaflops hisoblash quvvatiga ega.",
                "Bugun Toshkent shahrida Raqamli texnologiyalar vazirligi va xalqaro texnologik gigantlar hamkorligida tashkil etilgan eng zamonaviy Sun’iy Intellekt va Katta Ma’lumotlar Klasteri o‘z faoliyatini boshladi.\n\nUshbu loyiha «Raqamli O‘zbekiston – 2030» strategiyasining asosiy bosqichlaridan biri bo‘lib, davlat boshqaruvi, tibbiyot, transport va ta’lim sohalarida neyron tarmoqlar asosidagi yechimlarni joriy etishga xizmat qiladi.\n\nMarkaz doirasida 500 dan ortiq yosh mahalliy dasturchi va muhandislar uchun yuqori daromadli ish o‘rinlari yaratilgan bo‘lib, kelgusi yilda AI eksporti hajmini 100 million dollarga yetkazish ko‘zda tutilgan.",
                "texnologiya",
                "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=80",
                "Sardor Alimov",
                1420,
                89,
                1,
                "2026-11-24 10:30:00",
                "2026-11-24 10:30:00"
            ),
            (
                "O‘zbekiston milliy terma jamoasi saralash bosqichida muhim g‘alabani qo‘lga kiritdi",
                "Toshkentdagi «Bunyodkor» stadionida bo‘lib o‘tgan shiddatli uchrashuvda O‘zbekiston milliy terma jamoasi raqibini 2:0 hisobida mag‘lubiyatga uchratib, guruhda yaqqol peshqadamga aylandi.",
                "Jahon chempionati saralash bosqichi doirasidagi uchrashuvda hamyurtlarimiz ajoyib taktik o‘yin va jismoniy tayyorgarlik namoyish etishdi. Birinchi bo‘limning 34-daqiqasida chiroyli kombinatsiyadan so‘ng birinchi gol kiritildi.\n\nIkkinchi bo‘limda esa raqib himoyasidagi xatolikdan unumli foydalangan forvard hisobni 2:0 ko‘rinishiga keltirdi. Stadionga tashrif buyurgan 34 mingdan ziyod muxlislar jamoamizni tinimsiz qo‘llab-quvvatlab turishdi.\n\nUshbu g‘alabadan so‘ng terma jamoamiz muddatidan oldin keyingi pley-off bosqichiga yo‘llanmani deyarli naqd qildi.",
                "sport",
                "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?auto=format&fit=crop&w=1200&q=80",
                "Jasur Rahimov",
                2180,
                145,
                1,
                "2026-11-24 12:15:00",
                "2026-11-24 12:15:00"
            ),
            (
                "Yashil energetika: Samarqand va Navoiyda quvvati 1000 MVt bo‘lgan ulkan quyosh fotoelektr stansiyalari tarmoqqa ulandi",
                "Yangi energiya majmualari yiliga 2.5 milliard kilovatt-soat toza elektr energiyasi ishlab chiqaradi va 1.2 million xonadonni uzluksiz energiya bilan ta’minlaydi.",
                "O‘zbekistonda qayta tiklanuvchi energiya manbalarini rivojlantirish dasturi doirasida navbatdagi gigant quyosh stansiyalari to‘liq quvvat bilan yagona energetika tizimiga ulandi.\n\nLoyiha zamonaviy ikki tomonlama (bifacial) quyosh panellari va quyosh yo‘nalishini avtomatik kuzatuvchi intellektual treker tizimlari bilan jihozlangan. Bu oddiy stansiyalarga nisbatan 25 foiz ko‘proq energiya hosil qilish imkonini beradi.\n\nNatijada yiliga 1 milliard kub metr tabiiy gaz tejaladi va atmosferaga 1.5 million tonna zararli gazlar chiqishining oldi olinadi.",
                "uzbekiston",
                "https://images.unsplash.com/photo-1509391365360-2e959784a276?auto=format&fit=crop&w=1200&q=80",
                "Dilnoza Karimova",
                1890,
                97,
                0,
                "2026-11-24 09:00:00",
                "2026-11-24 09:00:00"
            ),
            (
                "Jahon moliya bozorlarida raqamli aktivlar va texnologik kompaniyalar aksiyalari keskin o‘sishni ko‘rsatmoqda",
                "Global investorlarning inflyatsiya sekinlashishi va foiz stavkalarining pasaytirilishi haqidagi umidlari fonida NASDAQ indeksi yangi tarixiy rekordni o‘rnatdi.",
                "Nyu-York fond birjasida o‘tgan savdo sessiyasi texnologik sektor uchun so‘nggi ikki yildagi eng sermahsul davr bo‘ldi. Yarimo‘tkazgichlar ishlab chiqaruvchi va sun’iy intellekt chiplari yaratuvchi kompaniyalar kapitallashuvi 8 foizdan ziyod o‘sdi.\n\nShu bilan birga, Osiyo va Yevropa birjalarida ham ijobiy tendensiya kuzatilmoqda. Tahlilchilar fikricha, global ta’minot zanjirlarining barqarorlashuvi va elektronika bozoridagi jonlanish jahon iqtisodiyoti uchun yangi o‘sish to‘lqinini boshlab berdi.",
                "iqtisodiyot",
                "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?auto=format&fit=crop&w=1200&q=80",
                "Bekzod Fayziyev",
                1120,
                64,
                0,
                "2026-11-24 08:30:00",
                "2026-11-24 08:30:00"
            ),
            (
                "Koinot sirlari: Jeyms Uebb teleskopi koinotning ilk davriga oid eng yorqin galaktikalar to‘dasini kashf etdi",
                "Astronomlar Katta Portlashdan atigi 350 million yil keyin vujudga kelgan, massasi kutilganidan 10 barobar katta bo‘lgan noyob galaktikalarni ro‘yxatga oldilar.",
                "NASA, ESA va Kanada koinot agentligi hamkorligidagi Jeyms Uebb kosmik teleskopi yordamida olingan chuqur infraqizil spektr tahlillari zamonaviy kosmologik modellarni qayta ko‘rib chiqishga undamoqda.\n\nOlimlarning ta’kidlashicha, ilk koinotdagi yulduzlar paydo bo‘lish sur’ati avval hisoblanganidan ancha tez sodir bo‘lgan. Yangi topilgan galaktikalar yulduzlararo gaz va changning intensiv chaqnashi bilan ajralib turadi.\n\nKashfiyot tafsilotlari xalqaro nufuzli «Nature» ilmiy jurnalida to‘liq chop etildi.",
                "fan",
                "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1200&q=80",
                "Olimjon Qodirov",
                3410,
                210,
                1,
                "2026-11-24 11:00:00",
                "2026-11-24 11:00:00"
            ),
            (
                "Gibrid va elektr transport vositalari ishlab chiqarish bo‘yicha yangi klaster qurilishi boshlandi",
                "Zavod to‘liq quvvatga chiqqach, yiliga 150 ming dona elektromobil ishlab chiqaradi va mahalliylashtirish darajasi 60 foizga yetkaziladi.",
                "Yangi sanoat majmuasi avtomatlashtirilgan robot payvandlash liniyalari, batareya yig‘ish sexi va aerodinamik sinov poligonini o‘z ichiga oladi.\n\nLoyihaning birinchi bosqichida tejamkor shahar elektromobillari va tijorat furgonlarini konveyerdan chiqarish rejalashtirilgan. Shuningdek, mamlakat bo‘ylab 2000 dan ziyod tezkor quvvatlash stansiyalari tarmog‘i barpo etiladi.",
                "uzbekiston",
                "https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=1200&q=80",
                "Farrux Usmonov",
                1640,
                78,
                0,
                "2026-11-24 07:45:00",
                "2026-11-24 07:45:00"
            ),
            (
                "Kiberxavfsizlikda yangi bosqich: Kvant shifrlash protokollari bank tizimlarida sinovdan o‘tkazildi",
                "Kvant kompyuterlari tahdidlariga chidamli bo‘lgan post-kvant kriptografik algoritmlari milliy to‘lov tizimiga muvaffaqiyatli integratsiya qilindi.",
                "Raqamli tranzaksiyalarning xavfsizligini ta’minlash maqsadida kiberxavfsizlik mutaxassislari yangi shifrlash standartini amaliyotga tatbiq etishdi. Ushbu tizim hatto kelajakdagi kvant superkompyuterlari tomonidan ham parolini buzish imkonsiz bo‘lgan matematik panjaralar (lattice-based cryptography) nazariyasiga asoslangan.",
                "texnologiya",
                "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=1200&q=80",
                "Malika To‘xtayeva",
                980,
                55,
                0,
                "2026-11-24 06:30:00",
                "2026-11-24 06:30:00"
            ),
            (
                "Shaxmat olamida sensatsiya: O‘zbekistonlik yosh grossmeyster nufuzli xalqaro turnir g‘olibi bo‘ldi",
                "Wijk aan Zee an’anaviy superturnirida hamyurtimiz jahonning eng kuchli 10 nafar shaxmatchisini ortda qoldirib, bosh sovrinni boshi uzra baland ko‘tardi.",
                "13 tur davom etgan murosasiz aqliy bahslarda grossmeysterimiz 9.5 ochko jamg‘ardi va birorta ham partiyada mag‘lubiyatga uchramadi. Oxirgi turda qora donalarda o‘ynagan hamyurtimiz chiroyli qurbonliklar evaziga raqib shohini mot holatiga keltirdi.",
                "sport",
                "https://images.unsplash.com/photo-1529699211952-734e80c4d42b?auto=format&fit=crop&w=1200&q=80",
                "Anvar Jo‘rayev",
                2560,
                198,
                0,
                "2026-11-24 13:00:00",
                "2026-11-24 13:00:00"
            )
        ]
        cur.executemany("""
        INSERT INTO articles (title, summary, content, category_slug, image_url, author, views_count, likes_count, is_breaking, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, articles)

        # Namunaviy sharhlar
        comments = [
            (1, "Akmal Zokirov", "Juda ajoyib yangilik! Sun'iy intellekt sohasidagi bu qadam yosh dasturchilarimiz uchun ulkan imkoniyat yaratadi."),
            (1, "Nodira Saidova", "Markaziy Osiyodagi eng yirik markaz bo'lishi quvonarli holat."),
            (2, "Sherzod Mirzayev", "Yigitlarga ofarin! O'yin shunchaki hayratlanarli bo'ldi, guruhdan 1-o'rinda chiqishimiz shart!"),
            (5, "Prof. Hakimov", "Kvant fizikasi va kosmologiya sohasidagi bunday kashfiyotlar insoniyatning koinot haqidagi tasavvurini o'zgartirmoqda.")
        ]
        cur.executemany("INSERT INTO comments (article_id, author_name, comment_text, created_at) VALUES (?, ?, ?, '2026-11-24 14:00:00')", comments)

    conn.commit()
    conn.close()
    print("[DB] Ma'lumotlar bazasi inisializatsiya qilindi va tayyor!")

class NewsAPIRequestHandler(BaseHTTPRequestHandler):
    """Barcha REST API so'rovlari va statik frontend fayllarini qayta ishlovchi server handleri"""

    def _set_headers(self, status=200, content_type="application/json; charset=utf-8"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(204)

    def _read_json(self):
        try:
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length > 0:
                raw_data = self.rfile.read(content_length).decode("utf-8")
                return json.loads(raw_data)
        except Exception as e:
            print("[JSON Parse Error]:", e)
        return {}

    def _send_json(self, data, status=200):
        self._set_headers(status, "application/json; charset=utf-8")
        self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))

    def _serve_static_file(self, file_path, content_type):
        if not os.path.exists(file_path):
            self._set_headers(404, "text/html; charset=utf-8")
            self.wfile.write(b"<h1>404 Sahifa topilmadi</h1>")
            return
        self._set_headers(200, content_type)
        with open(file_path, "rb") as f:
            self.wfile.write(f.read())

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)

        # 1. Frontend Bosh sahifasi
        if path == "/" or path == "/index.html":
            self._serve_static_file(os.path.join(PUBLIC_DIR, "index.html"), "text/html; charset=utf-8")
            return

        # 2. Statik fayllar (/public/...)
        if not path.startswith("/api/"):
            rel_path = path.lstrip("/")
            file_path = os.path.join(PUBLIC_DIR, rel_path)
            if os.path.exists(file_path) and os.path.isfile(file_path):
                mime_type, _ = mimetypes.guess_type(file_path)
                self._serve_static_file(file_path, mime_type or "application/octet-stream")
                return

        conn = get_db()
        cur = conn.cursor()

        # 3. GET /api/v1/categories - Kategoriyalar ro'yxati
        if path == "/api/v1/categories":
            cur.execute("""
            SELECT c.*, COUNT(a.id) as articles_count 
            FROM categories c
            LEFT JOIN articles a ON c.slug = a.category_slug
            GROUP BY c.id
            ORDER BY c.id ASC
            """)
            categories = [dict(row) for row in cur.fetchall()]
            conn.close()
            self._send_json({"success": True, "categories": categories})
            return

        # 4. GET /api/v1/breaking - Tezkor xabarlar
        if path == "/api/v1/breaking":
            cur.execute("""
            SELECT id, title, summary, category_slug, created_at, is_breaking
            FROM articles
            ORDER BY is_breaking DESC, created_at DESC
            LIMIT 6
            """)
            breaking = [dict(row) for row in cur.fetchall()]
            conn.close()
            self._send_json({"success": True, "breaking_news": breaking})
            return

        # 5. GET /api/v1/stats - Tizim statistikasi
        if path == "/api/v1/stats":
            cur.execute("SELECT COUNT(*) FROM articles")
            total_articles = cur.fetchone()[0]

            cur.execute("SELECT SUM(views_count) FROM articles")
            total_views = cur.fetchone()[0] or 0

            cur.execute("SELECT SUM(likes_count) FROM articles")
            total_likes = cur.fetchone()[0] or 0

            cur.execute("SELECT COUNT(*) FROM comments")
            total_comments = cur.fetchone()[0]

            cur.execute("""
            SELECT c.name, COUNT(a.id) as count
            FROM categories c
            LEFT JOIN articles a ON c.slug = a.category_slug
            GROUP BY c.id
            """)
            category_stats = [dict(row) for row in cur.fetchall()]

            conn.close()
            self._send_json({
                "success": True,
                "stats": {
                    "total_articles": total_articles,
                    "total_views": total_views,
                    "total_likes": total_likes,
                    "total_comments": total_comments,
                    "category_breakdown": category_stats
                }
            })
            return

        # 6. GET /api/v1/news - Yangiliklar ro'yxati (Filtr, Qidiruv, Saralash)
        if path == "/api/v1/news":
            category = params.get("category", [None])[0]
            search = params.get("search", [None])[0]
            sort = params.get("sort", ["newest"])[0]
            limit = int(params.get("limit", [50])[0])
            offset = int(params.get("offset", [0])[0])

            query = """
            SELECT a.*, c.name as category_name, c.color as category_color,
                   (SELECT COUNT(*) FROM comments WHERE article_id = a.id) as comments_count
            FROM articles a
            JOIN categories c ON a.category_slug = c.slug
            WHERE 1=1
            """
            args = []

            if category and category != "all":
                query += " AND a.category_slug = ?"
                args.append(category)

            if search:
                query += " AND (a.title LIKE ? OR a.summary LIKE ? OR a.author LIKE ?)"
                search_term = f"%{search}%"
                args.extend([search_term, search_term, search_term])

            if sort == "popular":
                query += " ORDER BY a.likes_count DESC, a.views_count DESC"
            elif sort == "views":
                query += " ORDER BY a.views_count DESC"
            else: # newest
                query += " ORDER BY a.created_at DESC"

            query += " LIMIT ? OFFSET ?"
            args.extend([limit, offset])

            cur.execute(query, args)
            articles = [dict(row) for row in cur.fetchall()]
            conn.close()
            self._send_json({"success": True, "count": len(articles), "news": articles})
            return

        # 7. GET /api/v1/news/{id} - Bitta yangilikni batafsil olish (va ko'rishlar sonini oshirish)
        if path.startswith("/api/v1/news/") and not path.endswith("/comments"):
            try:
                article_id = int(path.split("/")[-1])
                # Ko'rishlar sonini 1 taga oshirish
                cur.execute("UPDATE articles SET views_count = views_count + 1 WHERE id = ?", (article_id,))
                conn.commit()

                cur.execute("""
                SELECT a.*, c.name as category_name, c.color as category_color,
                       (SELECT COUNT(*) FROM comments WHERE article_id = a.id) as comments_count
                FROM articles a
                JOIN categories c ON a.category_slug = c.slug
                WHERE a.id = ?
                """, (article_id,))
                row = cur.fetchone()

                if not row:
                    conn.close()
                    self._send_json({"success": False, "message": "Maqola topilmadi"}, 404)
                    return

                article = dict(row)

                # Shu maqolaga tegishli sharhlar
                cur.execute("SELECT * FROM comments WHERE article_id = ? ORDER BY id DESC", (article_id,))
                comments = [dict(r) for r in cur.fetchall()]
                article["comments"] = comments

                conn.close()
                self._send_json({"success": True, "article": article})
                return
            except ValueError:
                pass

        # 8. GET /api/v1/news/{id}/comments - Sharhlar ro'yxati
        if path.startswith("/api/v1/news/") and path.endswith("/comments"):
            try:
                parts = path.split("/")
                article_id = int(parts[4])
                cur.execute("SELECT * FROM comments WHERE article_id = ? ORDER BY id DESC", (article_id,))
                comments = [dict(r) for r in cur.fetchall()]
                conn.close()
                self._send_json({"success": True, "comments": comments})
                return
            except Exception as e:
                pass

        conn.close()
        self._send_json({"success": False, "message": "Endpoint topilmadi"}, 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()
        conn = get_db()
        cur = conn.cursor()

        # 1. POST /api/v1/news - Yangi maqola qo'shish (Admin)
        if path == "/api/v1/news":
            title = body.get("title", "").strip()
            summary = body.get("summary", "").strip()
            content = body.get("content", "").strip()
            category_slug = body.get("category_slug", "texnologiya").strip()
            image_url = body.get("image_url", "").strip()
            author = body.get("author", "Tahririyat").strip()
            is_breaking = 1 if body.get("is_breaking") else 0

            if not title or not summary:
                conn.close()
                self._send_json({"success": False, "message": "Sarlavha (title) va qisqacha matn (summary) to'ldirilishi shart!"}, 400)
                return

            if not content:
                content = summary

            if not image_url:
                image_url = "https://images.unsplash.com/photo-1585829365295-ab7cd400c167?auto=format&fit=crop&w=1200&q=80"

            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cur.execute("""
            INSERT INTO articles (title, summary, content, category_slug, image_url, author, views_count, likes_count, is_breaking, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, 0, 0, ?, ?, ?)
            """, (title, summary, content, category_slug, image_url, author, is_breaking, now, now))
            new_id = cur.lastrowid
            conn.commit()

            cur.execute("""
            SELECT a.*, c.name as category_name, c.color as category_color 
            FROM articles a 
            JOIN categories c ON a.category_slug = c.slug 
            WHERE a.id = ?
            """, (new_id,))
            created_article = dict(cur.fetchone())
            conn.close()

            self._send_json({
                "success": True,
                "message": "Yangi maqola muvaffaqiyatli saqlandi!",
                "article": created_article
            }, 201)
            return

        # 2. POST /api/v1/news/{id}/like - Like bosish
        if path.startswith("/api/v1/news/") and path.endswith("/like"):
            try:
                parts = path.split("/")
                article_id = int(parts[4])
                cur.execute("UPDATE articles SET likes_count = likes_count + 1 WHERE id = ?", (article_id,))
                conn.commit()
                cur.execute("SELECT likes_count FROM articles WHERE id = ?", (article_id,))
                new_likes = cur.fetchone()[0]
                conn.close()
                self._send_json({"success": True, "likes_count": new_likes})
                return
            except Exception as e:
                conn.close()
                self._send_json({"success": False, "message": str(e)}, 400)
                return

        # 3. POST /api/v1/news/{id}/comments - Sharh qoldirish
        if path.startswith("/api/v1/news/") and path.endswith("/comments"):
            try:
                parts = path.split("/")
                article_id = int(parts[4])
                author_name = body.get("author_name", "Foydalanuvchi").strip() or "Anonim"
                comment_text = body.get("comment_text", "").strip()

                if not comment_text:
                    conn.close()
                    self._send_json({"success": False, "message": "Sharh matni bo'sh bo'lishi mumkin emas"}, 400)
                    return

                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cur.execute("INSERT INTO comments (article_id, author_name, comment_text, created_at) VALUES (?, ?, ?, ?)",
                            (article_id, author_name, comment_text, now))
                conn.commit()
                new_comment_id = cur.lastrowid
                conn.close()

                self._send_json({
                    "success": True,
                    "message": "Sharh qo'shildi",
                    "comment": {
                        "id": new_comment_id,
                        "article_id": article_id,
                        "author_name": author_name,
                        "comment_text": comment_text,
                        "created_at": now
                    }
                }, 201)
                return
            except Exception as e:
                conn.close()
                self._send_json({"success": False, "message": str(e)}, 400)
                return

        conn.close()
        self._send_json({"success": False, "message": "Endpoint topilmadi"}, 404)

    def do_PUT(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()
        conn = get_db()
        cur = conn.cursor()

        # PUT /api/v1/news/{id} - Maqolani tahrirlash (Admin)
        if path.startswith("/api/v1/news/"):
            try:
                article_id = int(path.split("/")[-1])
                cur.execute("SELECT * FROM articles WHERE id = ?", (article_id,))
                existing = cur.fetchone()
                if not existing:
                    conn.close()
                    self._send_json({"success": False, "message": "Tahrirlash uchun maqola topilmadi"}, 404)
                    return

                title = body.get("title", existing["title"]).strip()
                summary = body.get("summary", existing["summary"]).strip()
                content = body.get("content", existing["content"]).strip()
                category_slug = body.get("category_slug", existing["category_slug"]).strip()
                image_url = body.get("image_url", existing["image_url"]).strip()
                author = body.get("author", existing["author"]).strip()
                is_breaking = 1 if body.get("is_breaking", existing["is_breaking"]) else 0
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                cur.execute("""
                UPDATE articles
                SET title = ?, summary = ?, content = ?, category_slug = ?, image_url = ?, author = ?, is_breaking = ?, updated_at = ?
                WHERE id = ?
                """, (title, summary, content, category_slug, image_url, author, is_breaking, now, article_id))
                conn.commit()

                cur.execute("""
                SELECT a.*, c.name as category_name, c.color as category_color 
                FROM articles a 
                JOIN categories c ON a.category_slug = c.slug 
                WHERE a.id = ?
                """, (article_id,))
                updated_article = dict(cur.fetchone())
                conn.close()

                self._send_json({
                    "success": True,
                    "message": "Maqola muvaffaqiyatli yangilandi!",
                    "article": updated_article
                })
                return
            except Exception as e:
                conn.close()
                self._send_json({"success": False, "message": str(e)}, 400)
                return

        conn.close()
        self._send_json({"success": False, "message": "Endpoint topilmadi"}, 404)

    def do_DELETE(self):
        parsed = urlparse(self.path)
        path = parsed.path
        conn = get_db()
        cur = conn.cursor()

        # DELETE /api/v1/news/{id} - Maqolani o'chirish (Admin)
        if path.startswith("/api/v1/news/"):
            try:
                article_id = int(path.split("/")[-1])
                cur.execute("SELECT id FROM articles WHERE id = ?", (article_id,))
                if not cur.fetchone():
                    conn.close()
                    self._send_json({"success": False, "message": "O'chirish uchun maqola topilmadi"}, 404)
                    return

                cur.execute("DELETE FROM comments WHERE article_id = ?", (article_id,))
                cur.execute("DELETE FROM articles WHERE id = ?", (article_id,))
                conn.commit()
                conn.close()

                self._send_json({
                    "success": True,
                    "message": f"ID {article_id} bo'lgan maqola muvaffaqiyatli o'chirildi!"
                })
                return
            except Exception as e:
                conn.close()
                self._send_json({"success": False, "message": str(e)}, 400)
                return

        conn.close()
        self._send_json({"success": False, "message": "Endpoint topilmadi"}, 404)

def run_server():
    init_db()
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, NewsAPIRequestHandler)
    print("=" * 60)
    print(f"✨ KUNLIK YANGILIKLAR REST API TIZIMI ISHGA TUSHDI!")
    print(f"🌐 Veb-portal manzili: http://localhost:{PORT}")
    print(f"📡 REST API Endpoint: http://localhost:{PORT}/api/v1/news")
    print(f"⚙️ Admin Paneli:      http://localhost:{PORT}#admin")
    print("=" * 60)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[Server to'xtatildi]")
        httpd.server_close()

if __name__ == "__main__":
    run_server()
