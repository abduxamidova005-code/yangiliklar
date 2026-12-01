# -*- coding: utf-8 -*-
"""
Seed 26+ Rich News Articles into news.db
"""

import sqlite3
import os

DB_FILE = r"C:\Users\user\.gemini\antigravity\scratch\kunlik_yangiliklar_tizimi\news.db"

ARTICLES_DATA = [
    # 1. Texnologiya
    (
        "O‘zbekistonda yangi avlod sun’iy intellekt klasteri va superkompyuter markazi ishga tushirildi",
        "Toshkent IT Park hududida Markaziy Osiyodagi eng yirik sun’iy intellekt ma’lumotlar markazi rasman faoliyatini boshladi. Markaz sekundiga 10 petaflops hisoblash quvvatiga ega.",
        "Bugun Toshkent shahrida Raqamli texnologiyalar vazirligi va xalqaro texnologik gigantlar hamkorligida tashkil etilgan eng zamonaviy Sun’iy Intellekt va Katta Ma’lumotlar Klasteri o‘z faoliyatini boshladi.\n\nUshbu loyiha «Raqamli O‘zbekiston – 2030» strategiyasining asosiy bosqichlaridan biri bo‘lib, davlat boshqaruvi, tibbiyot, transport va ta’lim sohalarida neyron tarmoqlar asosidagi yechimlarni joriy etishga xizmat qiladi.\n\nMarkaz doirasida 500 dan ortiq yosh mahalliy dasturchi va muhandislar uchun yuqori daromadli ish o‘rinlari yaratilgan bo‘lib, kelgusi yilda AI eksporti hajmini 100 million dollarga yetkazish ko‘zda tutilgan.",
        "texnologiya",
        "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=80",
        "Sardor Alimov",
        1850,
        142,
        1,
        "2026-11-24 10:30:00",
        "2026-11-24 10:30:00"
    ),
    (
        "Gumanoid robotlar ishlab chiqarish: Sanoat konveyerlarida inson mehnatini yengillatuvchi yangi avlod robotlari",
        "Dunyoning yetakchi robototexnika korxonalari avtomobil yig'ish va og'ir logistika jarayonlarini 95% aniqlik bilan bajaruvchi avtonom sun'iy intellektli robotlarni taqdim etdi.",
        "Yangi avlod robotlari taktil sensorlar, 3D ko'rish kameralari va ilg'or harakat algoritmlari bilan jihozlangan. Ular odamlar bilan yonma-yon xavfsiz ishlash qobiliyatiga ega.\n\nSinovlar shuni ko'rsatdiki, ushbu robotlar ishlab chiqarish samaradorligini 40 foizga oshiradi va baxtsiz hodisalar xavfini deyarli nolga tushiradi.",
        "texnologiya",
        "https://images.unsplash.com/photo-1485827404703-89b55fcc595e?auto=format&fit=crop&w=1200&q=80",
        "Azizbek Nurmatov",
        1240,
        88,
        0,
        "2026-11-24 11:15:00",
        "2026-11-24 11:15:00"
    ),
    (
        "Kiberxavfsizlikda yangi bosqich: Kvant shifrlash protokollari bank tizimlarida sinovdan o‘tkazildi",
        "Kvant kompyuterlari tahdidlariga chidamli bo‘lgan post-kvant kriptografik algoritmlari milliy to‘lov tizimiga muvaffaqiyatli integratsiya qilindi.",
        "Raqamli tranzaksiyalarning xavfsizligini ta’minlash maqsadida kiberxavfsizlik mutaxassislari yangi shifrlash standartini amaliyotga tatbiq etishdi. Ushbu tizim hatto kelajakdagi kvant superkompyuterlari tomonidan ham parolini buzish imkonsiz bo‘lgan matematik panjaralar nazariyasiga asoslangan.",
        "texnologiya",
        "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?auto=format&fit=crop&w=1200&q=80",
        "Malika To‘xtayeva",
        980,
        65,
        0,
        "2026-11-24 06:30:00",
        "2026-11-24 06:30:00"
    ),
    (
        "Flagman smartfonlar inqilobi: 2 nanometrli protsessorlar va 3 kunlik batareya quvvati",
        "Yangi arxitekturadagi protsessorlar energiya sarfini 45% kamaytirgan holda sun'iy intellekt vazifalarini to'g'ridan-to'g'ri qurilmaning o'zida internetga bog'lanmagan holda bajaradi.",
        "Smartfon ishlab chiqaruvchilari yangi kremniy-uglerodli akkumulyator texnologiyasini joriy qilishdi. Bu 15 daqiqada 100% zaryadlash va batareyani 3 kun davomida faol ishlatish imkonini beradi.",
        "texnologiya",
        "https://images.unsplash.com/photo-1511707171634-5f897ff02560?auto=format&fit=crop&w=1200&q=80",
        "Bobur Shokirov",
        1560,
        112,
        0,
        "2026-11-23 18:20:00",
        "2026-11-23 18:20:00"
    ),

    # 2. O'zbekiston
    (
        "Toshkent shahrida yangi yerosti va yerusti tezyurar jamoat transporti liniyalari foydalanishga topshirildi",
        "Poytaxtning Sergeli, Yangihayot va Yunusobod tumanlarini bog'lovchi yangi yo'nalishlar kuniga 300 ming yo'lovchiga xizmat ko'rsatib, shahar tirbandligini 35% ga qisqartiradi.",
        "Toshkent shahrida zamonaviy avtomatlashtirilgan elektrobuslar va yangi metro bekatlari foydalanishga topshirildi. Barcha transport vositalari konditsionerlar, USB portlar va nogironligi bo'lgan shaxslar uchun maxsus panduslar bilan jihozlangan.",
        "uzbekiston",
        "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?auto=format&fit=crop&w=1200&q=80",
        "Nodirbek Yusupov",
        2410,
        175,
        1,
        "2026-11-24 09:45:00",
        "2026-11-24 09:45:00"
    ),
    (
        "Samarqandda Butunjahon Turizm Forumi o‘z ishini boshladi: 120 dan ortiq davlat delegatlari tashrif buyurdi",
        "Registon maydonida o'tkazilgan tantanali ochilish marosimida Ipak yo'li merosini raqamlashtirish va yangi transkontinental sayyohlik marshrutlari taqdim etildi.",
        "Xalqaro forum doirasida O'zbekiston turizm salohiyatini oshirish bo'yicha 1.5 milliard dollarlik yangi mehmonxona va kurort loyihalari bo'yicha shartnomalar imzolandi.",
        "uzbekiston",
        "https://images.unsplash.com/photo-1569154941061-e231b4725ef1?auto=format&fit=crop&w=1200&q=80",
        "Shahnoza Alimova",
        1980,
        134,
        0,
        "2026-11-24 08:10:00",
        "2026-11-24 08:10:00"
    ),
    (
        "Yashil energetika: Samarqand va Navoiyda quvvati 1000 MVt bo‘lgan ulkan quyosh fotoelektr stansiyalari tarmoqqa ulandi",
        "Yangi energiya majmualari yiliga 2.5 milliard kilovatt-soat toza elektr energiyasi ishlab chiqaradi va 1.2 million xonadonni uzluksiz energiya bilan ta’minlaydi.",
        "O‘zbekistonda qayta tiklanuvchi energiya manbalarini rivojlantirish dasturi doirasida navbatdagi gigant quyosh stansiyalari to‘liq quvvat bilan yagona energetika tizimiga ulandi.\n\nLoyiha zamonaviy ikki tomonlama quyosh panellari bilan jihozlangan bo'lib, yiliga 1 milliard kub metr tabiiy gaz tejalishini ta'minlaydi.",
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
        "«Afrosiyob» tezyurar poyezdlari tarmog‘i Xiva va Nukus shaharlarigacha uzaytirilmoqda",
        "Buxoro – Miskin – Xiva temir yo'lining elektrlashtirilishi to'liq yakunlanib, Toshkentdan Xivagacha bo'lgan safar vaqti 6 soatgacha qisqaradi.",
        "Yangi tezyurar qatnovlar orqali mahalliy va xorijiy sayyohlar uchun qadimiy Xiva shahriga qulay va tez yetib borish imkoniyati yaratildi. Poyezdlar eng yuqori qulaylik toifasidagi vagonlar bilan ta'minlangan.",
        "uzbekiston",
        "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=1200&q=80",
        "Otabek Hamroyev",
        1750,
        120,
        0,
        "2026-11-23 15:30:00",
        "2026-11-23 15:30:00"
    ),

    # 3. Sport
    (
        "O‘zbekiston milliy terma jamoasi saralash bosqichida muhim g‘alabani qo‘lga kiritdi",
        "Toshkentdagi «Bunyodkor» stadionida bo‘lib o‘tgan shiddatli uchrashuvda O‘zbekiston milliy terma jamoasi raqibini 2:0 hisobida mag‘lubiyatga uchratib, guruhda yaqqol peshqadamga aylandi.",
        "Jahon chempionati saralash bosqichi doirasidagi uchrashuvda hamyurtlarimiz ajoyib taktik o‘yin va jismoniy tayyorgarlik namoyish etishdi. Stadionga tashrif buyurgan 34 mingdan ziyod muxlislar jamoamizni tinimsiz qo‘llab-quvvatladilar.",
        "sport",
        "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?auto=format&fit=crop&w=1200&q=80",
        "Jasur Rahimov",
        3180,
        245,
        1,
        "2026-11-24 12:15:00",
        "2026-11-24 12:15:00"
    ),
    (
        "Shaxmat olamida sensatsiya: O‘zbekistonlik yosh grossmeyster nufuzli xalqaro turnir g‘olibi bo‘ldi",
        "Wijk aan Zee an’anaviy superturnirida hamyurtimiz jahonning eng kuchli 10 nafar shaxmatchisini ortda qoldirib, bosh sovrinni boshi uzra baland ko‘tardi.",
        "13 tur davom etgan murosasiz aqliy bahslarda grossmeysterimiz 9.5 ochko jamg‘ardi va birorta ham partiyada mag‘lubiyatga uchramadi.",
        "sport",
        "https://images.unsplash.com/photo-1529699211952-734e80c4d42b?auto=format&fit=crop&w=1200&q=80",
        "Anvar Jo‘rayev",
        2560,
        198,
        0,
        "2026-11-24 13:00:00",
        "2026-11-24 13:00:00"
    ),
    (
        "Boks bo‘yicha Jahon Chempionati: O‘zbekiston charm qo‘lqop ustalari 5 ta oltin medalni qo‘lga kiritishdi",
        "Braziliyada o'tkazilgan musobaqada milliy terma jamoamiz umumjamoa hisobida birinchi o'rinni egallab, jahon yetakchiligini yana bir bor tasdiqladi.",
        "Final janglarida vakillarimiz taktika va chidamlilik bobida raqiblariga hech qanday imkoniyat qoldirishmadi. Ayniqsa, og'ir vazndagi nokaut butun zalni lol qoldirdi.",
        "sport",
        "https://images.unsplash.com/photo-1549719386-74dfcbf7dbed?auto=format&fit=crop&w=1200&q=80",
        "Rustam Qosimov",
        2290,
        182,
        0,
        "2026-11-23 21:00:00",
        "2026-11-23 21:00:00"
    ),
    (
        "Yoshlar Olimpiadasi saralash musobaqalari: Yengil atletika bo'yicha yangi rekordlar o'rnatildi",
        "Poytaxtimizda o'tkazilgan musobaqada yosh sportchilar 100 metrga yugurish va uzunlikka sakrashda milliy rekordlarni yangiladilar.",
        "Xalqaro toifadagi hakamlar yosh atletlarimizning xalqaro standartlarga to'liq javob beruvchi texnikasini yuqori baholashdi.",
        "sport",
        "https://images.unsplash.com/photo-1461896836934-ffe607ba8211?auto=format&fit=crop&w=1200&q=80",
        "Kamola Ziyoyeva",
        1150,
        76,
        0,
        "2026-11-23 16:40:00",
        "2026-11-23 16:40:00"
    ),

    # 4. Iqtisodiyot
    (
        "Jahon moliya bozorlarida raqamli aktivlar va texnologik kompaniyalar aksiyalari keskin o‘sishni ko‘rsatmoqda",
        "Global investorlarning inflyatsiya sekinlashishi va foiz stavkalarining pasaytirilishi haqidagi umidlari fonida NASDAQ indeksi yangi tarixiy rekordni o‘rnatdi.",
        "Nyu-York fond birjasida o‘tgan savdo sessiyasi texnologik sektor uchun so‘nggi ikki yildagi eng sermahsul davr bo‘ldi. Yarimo‘tkazgichlar ishlab chiqaruvchi va sun’iy intellekt chiplari yaratuvchi kompaniyalar kapitallashuvi 8 foizdan ziyod o‘sdi.",
        "iqtisodiyot",
        "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?auto=format&fit=crop&w=1200&q=80",
        "Bekzod Fayziyev",
        1420,
        94,
        0,
        "2026-11-24 08:30:00",
        "2026-11-24 08:30:00"
    ),
    (
        "Fintech sohasida yangilik: Markaziy Osiyo bo'ylab bir zumda bepul pul o'tkazish milliy platformasi yaratildi",
        "Banklararo yangi qiring tizimi QR-kod orqali bir necha soniyada 0% komissiya bilan xalqaro pul jo'natmalarini amalga oshirish imkonini taqdim etdi.",
        "Ushbu xizmat mahalliy tadbirkorlar va aholi uchun to'lov xarajatlarini yiliga yuzlab million dollarga qisqartiradi hamda elektron tijorat aylanmasini keskin oshiradi.",
        "iqtisodiyot",
        "https://images.unsplash.com/photo-1559526324-4b87b5e36e44?auto=format&fit=crop&w=1200&q=80",
        "Zohid Ergashev",
        1870,
        129,
        1,
        "2026-11-24 10:15:00",
        "2026-11-24 10:15:00"
    ),
    (
        "Oltin narxi jahon birjalarida yangi cho‘qqiga chiqdi: Troy unsiyasi 2750 dollardan oshdi",
        "Global noaniqliklar va markaziy banklarning oltin zaxiralarini ko'paytirish siyosati qimmatbaho metallarga bo'lgan talabni rekord darajaga ko'tardi.",
        "O'zbekiston Markaziy bankining sof xalqaro oltin-valyuta zaxiralari hajmi yangi rekord darajaga yetib, milliy moliyaviy barqarorlikni mustahkamladi.",
        "iqtisodiyot",
        "https://images.unsplash.com/photo-1610375461246-83df859d849d?auto=format&fit=crop&w=1200&q=80",
        "Madina Rasulova",
        2100,
        146,
        0,
        "2026-11-23 19:50:00",
        "2026-11-23 19:50:00"
    ),
    (
        "Xalqaro logistika koridori: Transkaspiy yo'nalishida yuk tashish hajmi 2 baravarga ortdi",
        "Yangi multimodal temir yo'l va dengiz portlari zanjiri Xitoydan Yevropaga tovarlarni yetkazib berish vaqtini 12 kunga qisqartirdi.",
        "Toshkentda o'tkazilgan xalqaro transport sammitida yagona tarif va elektron bojxona deklaratsiyasi joriy etildi.",
        "iqtisodiyot",
        "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&w=1200&q=80",
        "Ulug'bek Sayidov",
        1380,
        83,
        0,
        "2026-11-23 14:10:00",
        "2026-11-23 14:10:00"
    ),

    # 5. Ilm-fan & Koinot
    (
        "Koinot sirlari: Jeyms Uebb teleskopi koinotning ilk davriga oid eng yorqin galaktikalar to‘dasini kashf etdi",
        "Astronomlar Katta Portlashdan atigi 350 million yil keyin vujudga kelgan, massasi kutilganidan 10 barobar katta bo‘lgan noyob galaktikalarni ro‘yxatga oldilar.",
        "NASA, ESA va Kanada koinot agentligi hamkorligidagi Jeyms Uebb kosmik teleskopi yordamida olingan chuqur infraqizil spektr tahlillari zamonaviy kosmologik modellarni qayta ko‘rib chiqishga undamoqda.\n\nKashfiyot tafsilotlari xalqaro nufuzli «Nature» ilmiy jurnalida to‘liq chop etildi.",
        "fan",
        "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=1200&q=80",
        "Olimjon Qodirov",
        3650,
        289,
        1,
        "2026-11-24 11:00:00",
        "2026-11-24 11:00:00"
    ),
    (
        "Mars missiyasi: Yangi avlod roveri qizil sayyora tubida qadimiy suv havzasi va organik birikmalar izlarini topdi",
        "Qoya jinslarini burg'ilash natijasida olingan namunalarda 3.5 milliard yil oldin mavjud bo'lgan ko'l cho'kindilari va murakkab uglerod zanjirlari aniqlandi.",
        "Olimlar ushbu namunalar kelgusi kosmik kema orqali Yerga olib kelinishi va to'liq laboratoriya tekshiruvidan o'tkazilishini ma'lum qilishdi.",
        "fan",
        "https://images.unsplash.com/photo-1614728894747-a83421e2b9c9?auto=format&fit=crop&w=1200&q=80",
        "Temur Sobirov",
        2840,
        215,
        0,
        "2026-11-23 20:30:00",
        "2026-11-23 20:30:00"
    ),
    (
        "Okean tubi tadqiqotlari: 8000 metr chuqurlikda yashaydigan 50 dan ortiq yangi tirik jonzot turlari kashf qilindi",
        "Chuqur suv osti batiskaflari yordamida Mariana botig'i yaqinida fotosintezga muhtoj bo'lmagan, oltingugurt bakteriyalari bilan oziqlanuvchi ajoyib mavjudotlar videoga olindi.",
        "Tadqiqot dengiz biologiyasi va dorishunoslik sohasida yangi antibiotiklar yaratish uchun noyob molekulalarni berishi kutilmoqda.",
        "fan",
        "https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=1200&q=80",
        "Gulnoza Saidova",
        1910,
        143,
        0,
        "2026-11-23 12:45:00",
        "2026-11-23 12:45:00"
    ),

    # 6. Dunyo / Xalqaro
    (
        "BMT Bosh Assambleyasi sun'iy intellektdan tinch maqsadlarda foydalanish bo'yicha global rezolyutsiyani qabul qildi",
        "193 ta davlat bir ovozdan AI texnologiyalarini inson huquqlari va kiberxavfsizlik me'yorlariga qat'iy mos kelishini ta'minlashga kelishib oldilar.",
        "Rezolyutsiya rivojlanayotgan davlatlarga texnologik transfer va ilmiy resurslarni teng taqsimlash majburiyatini yuklaydi.",
        "dunyo",
        "https://images.unsplash.com/photo-1541872703-74c5e44368f9?auto=format&fit=crop&w=1200&q=80",
        "Elyor Vohidov",
        1670,
        98,
        0,
        "2026-11-24 07:20:00",
        "2026-11-24 07:20:00"
    ),
    (
        "Global iqlim sammiti: 80 ta yirik sanoat davlati metan chiqindilarini 50% ga qisqartirish majburiyatini oldi",
        "Parij iqlim kelishuvi doirasida toza texnologiyalarga o'tish uchun maxsus 100 milliard dollarlik xalqaro investitsiya jamg'armasi tuzildi.",
        "Sammitda qayta tiklanuvchi energiya va o'rmonlarni saqlash loyihalariga ustuvorlik berilishi qayd etildi.",
        "dunyo",
        "https://images.unsplash.com/photo-1497435334941-8c899ee9e8e9?auto=format&fit=crop&w=1200&q=80",
        "Nigora Mansurova",
        1320,
        81,
        0,
        "2026-11-23 17:15:00",
        "2026-11-23 17:15:00"
    ),

    # 7. Madaniyat & San'at
    (
        "Alisher Navoiy nomidagi Davlat Akademik Katta Teatrida xalqaro opera va balet festivali boshlandi",
        "Italiya, Fransiya va Avstriyaning mashhur dirijyorlari hamda solistlari ishtirokida jahon mumtoz asarlari sahnada yangramoqda.",
        "Premyera spektaklida milliy va Yevropa musiqiy an'analari uyg'unlashgan noyob sahna asari tomoshabinlar olqishiga sazovor bo'ldi.",
        "madaniyat",
        "https://images.unsplash.com/photo-1507676184212-d03ab07a01bf?auto=format&fit=crop&w=1200&q=80",
        "Gavhar Shukurova",
        1460,
        115,
        0,
        "2026-11-24 09:30:00",
        "2026-11-24 09:30:00"
    ),
    (
        "Ipak Yo‘li xalqaro kinofestivali: 40 dan ortiq davlatning eng yaxshi badiiy va hujjatli filmlari namoyish etilmoqda",
        "Toshkent, Buxoro va Xiva kinoteatrlarida o'tkazilayotgan nufuzli festivalda jahonga mashhur aktyor va rejissyorlar yosh kinematograflarga mahorat darslari o'tishmoqda.",
        "G'olib filmlar xalqaro hakamlar hay'ati tomonidan «Oltin Humo» statuetkasi va qimmatbaho mukofotlar bilan taqdirlanadi.",
        "madaniyat",
        "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1200&q=80",
        "Jamshid Tolipov",
        1790,
        138,
        0,
        "2026-11-23 19:10:00",
        "2026-11-23 19:10:00"
    ),

    # 8. Avto & Transport
    (
        "Gibrid va elektr transport vositalari ishlab chiqarish bo‘yicha yangi klaster qurilishi boshlandi",
        "Zavod to‘liq quvvatga chiqqach, yiliga 150 ming dona elektromobil ishlab chiqaradi va mahalliylashtirish darajasi 60 foizga yetkaziladi.",
        "Yangi sanoat majmuasi avtomatlashtirilgan robot payvandlash liniyalari, batareya yig‘ish sexi va aerodinamik sinov poligonini o‘z ichiga oladi.",
        "uzbekiston",
        "https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=1200&q=80",
        "Farrux Usmonov",
        2140,
        168,
        1,
        "2026-11-24 07:45:00",
        "2026-11-24 07:45:00"
    ),
    (
        "Aviatsiyada yangi bosqich: Toshkentdan Nyu-York, Tokio va Londonga to'g'ridan-to'g'ri yangi reyslar ochildi",
        "Yangi avlod Boeing 787 Dreamliner samolyotlari yo'lovchilarga maksimal qulaylik va eng tezkor parvoz xizmatini taqdim etmoqda.",
        "Xalqaro aviatashuvlar ko'lamining kengayishi O'zbekistonning mintaqaviy aviahab sifatidagi mavqeini yanada mustahkamlaydi.",
        "uzbekiston",
        "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?auto=format&fit=crop&w=1200&q=80",
        "Dildora Karomatova",
        1890,
        144,
        0,
        "2026-11-23 13:40:00",
        "2026-11-23 13:40:00"
    )
]

def seed():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    # Yangi kategoriyalar
    categories = [
        ("Texnologiya & AI", "texnologiya", "cpu", "#87A7D0"),
        ("O‘zbekiston", "uzbekiston", "map-pin", "#C18DB4"),
        ("Jahon xabarlari", "dunyo", "globe", "#27425D"),
        ("Iqtisodiyot & Biznes", "iqtisodiyot", "trending-up", "#E2CAD8"),
        ("Sport olami", "sport", "award", "#0E1B48"),
        ("Ilm-fan & Ekologiya", "fan", "zap", "#87A7D0"),
        ("Madaniyat & San'at", "madaniyat", "palette", "#C18DB4")
    ]
    cur.execute("DELETE FROM categories")
    cur.executemany("INSERT INTO categories (name, slug, icon, color) VALUES (?, ?, ?, ?)", categories)

    # Barcha maqolalarni tozalab, 26 ta yangi sifatli maqola bilan to'ldirish
    cur.execute("DELETE FROM articles")
    cur.executemany("""
    INSERT INTO articles (title, summary, content, category_slug, image_url, author, views_count, likes_count, is_breaking, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ARTICLES_DATA)

    conn.commit()
    cur.execute("SELECT COUNT(*) FROM articles")
    print(f"Muvaffaqiyatli to'ldirildi! Jami maqolalar soni: {cur.fetchone()[0]}")
    conn.close()

if __name__ == "__main__":
    seed()
