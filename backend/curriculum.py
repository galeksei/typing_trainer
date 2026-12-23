from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


STAGES: List[Dict[str, str]] = [
    {
        "id": "home-row",
        "order": "1",
        "title": "Stage 1: Home Row",
        "ru_title": "Основной ряд",
        "description": "Anchor your fingers on ФЫВА ОЛДЖ with index fingers on the tactile bumps А and О.",
    },
    {
        "id": "top-row",
        "order": "2",
        "title": "Stage 2: Top Row",
        "ru_title": "Верхний ряд",
        "description": "Extend upward to ЙЦУКЕН ГШЩЗХЪ while returning smoothly to the home row.",
    },
    {
        "id": "bottom-row",
        "order": "3",
        "title": "Stage 3: Bottom Row & Ё",
        "ru_title": "Нижний ряд и Ё",
        "description": "Complete all 33 Cyrillic letters by mastering ЯЧСМИТЬБЮ and Ё.",
    },
    {
        "id": "modifiers",
        "order": "4",
        "title": "Stage 4: Capitals, Punctuation & Numbers",
        "ru_title": "Регистр, знаки и цифры",
        "description": "Build real-world typing fluency with Shift capitals, punctuation marks, and digits.",
    },
    {
        "id": "mastery",
        "order": "5",
        "title": "Stage 5: Full Keyboard Mastery",
        "ru_title": "Свободная печать",
        "description": "Accelerate speed and rhythm with high-frequency vocabulary, proverbs, and passages.",
    },
]


LESSONS: List[Dict[str, Any]] = [
    # --- STAGE 1: HOME ROW ---
    {
        "id": "home-core",
        "number": 1,
        "stage_id": "home-row",
        "title": "Home Row Core",
        "ru_title": "База: А, О, В, Л",
        "new_keys": ["а", "о", "в", "л"],
        "description": "Place your left index finger on А (F) and right index on О (J). Feel the tactile bumps.",
        "tip": "Keep your wrists relaxed and tap Space with your thumb.",
        "exercises": [
            {
                "title": "Homing Keys Rhythm",
                "text": "аоао оаоа ааоо ооаа ао оа аоа оао ао оа аа оо аоао оаоа",
            },
            {
                "title": "Add Middle Fingers (В, Л)",
                "text": "ваол лоав авол лова вл лв влв лвл ва ол во ал ла ов ав ло",
            },
            {
                "title": "First Russian Words",
                "text": "вал вол овал алло лов лова вол вал овал алло вал овал вол",
            },
        ],
        "exam": {
            "title": "Home Core Beat Exam",
            "text": "вал вол овал алло лов лова авол лова вал овал вол алло вал овал лова вол",
            "min_wpm": 15,
            "star2_wpm": 21,
            "star3_wpm": 28,
            "max_errors": 4,
        },
    },
    {
        "id": "home-full",
        "number": 2,
        "stage_id": "home-row",
        "title": "Full Home Row",
        "ru_title": "Основной ряд: Ф, Ы, Д, Ж",
        "new_keys": ["ф", "ы", "д", "ж"],
        "description": "Bring in your ring fingers (Ы, Д) and pinkies (Ф, Ж) to cover the full home row.",
        "tip": "Move only the finger needed for Ф or Ж; keep your other fingers resting lightly on the home keys.",
        "exercises": [
            {
                "title": "Ring & Pinky Drills",
                "text": "фыва олдж фыв джл фы дж ыд фж фыва олдж фыва олдж авыф ждло",
            },
            {
                "title": "Home Row Combinations",
                "text": "фада жада выл дыл фал дал жал вод лад лыж лож выв дов овод",
            },
            {
                "title": "Real Home Row Words",
                "text": "вода лада жало лыжа ложа вывод довод вылов жажда ждала давал выдал",
            },
            {
                "title": "Home Row Flow",
                "text": "вода овод лада ждала вылов вывод давал довод лыжа ложа жажда",
            },
        ],
        "exam": {
            "title": "Full Home Row Beat Exam",
            "text": "вода лада жало лыжа ложа вывод довод вылов жажда ждала давал выдал овод фалда",
            "min_wpm": 16,
            "star2_wpm": 22,
            "star3_wpm": 30,
            "max_errors": 4,
        },
    },
    {
        "id": "home-reach",
        "number": 3,
        "stage_id": "home-row",
        "title": "Home Row Reach",
        "ru_title": "Центр и край: П, Р, Э",
        "new_keys": ["п", "р", "э"],
        "description": "Reach inward with your index fingers for П and Р, and outward with your right pinky for Э.",
        "tip": "After pressing П, Р, or Э, immediately return your finger back to А, О, or Ж.",
        "exercises": [
            {
                "title": "Index Reach (П, Р) & Э",
                "text": "ап ор па ро апр ора пр рп жэ эж эра ап ор па ро жэ эж пр рп",
            },
            {
                "title": "Short Reach Words",
                "text": "пора пара дар пар жар пол вор двор плод фара жара лапа эра орда",
            },
            {
                "title": "Longer Home Row Words",
                "text": "правда пожар повар провод право порода подвал парад флора опора радар",
            },
            {
                "title": "Home Row Mastery Drill",
                "text": "пора парад повар правда пожар провод флора эра двор плод опора прорыв",
            },
        ],
        "exam": {
            "title": "Home Row Mastery Beat Exam",
            "text": "правда повар пожар провод подвал парад флора опора радар пора двор плод эра прорыв лапа жара",
            "min_wpm": 17,
            "star2_wpm": 24,
            "star3_wpm": 32,
            "max_errors": 4,
        },
    },
    # --- STAGE 2: TOP ROW ---
    {
        "id": "top-index",
        "number": 4,
        "stage_id": "top-row",
        "title": "Top Row Index",
        "ru_title": "Верхний ряд: К, Е, Н, Г",
        "new_keys": ["к", "е", "н", "г"],
        "description": "Reach up with your left index for К and Е, and right index for Н and Г.",
        "tip": "These four letters are among the most common in Russian—take your time building clean muscle memory.",
        "exercises": [
            {
                "title": "Upward Index Reaches",
                "text": "ак ае он ог ка еа но го кенг гекн ке нг ен кг ак ае он ог",
            },
            {
                "title": "Everyday Words",
                "text": "окно река нога гора кофе кран век пена вена клен флаг враг поле",
            },
            {
                "title": "Multi-Syllable Words",
                "text": "дерево дорога город огород погода ведро корова корона экран пенал",
            },
            {
                "title": "Phrases Without Looking",
                "text": "окно на город дорога на река погода как подарок перевод проверка коллега",
            },
        ],
        "exam": {
            "title": "Top Index Beat Exam",
            "text": "дерево дорога город погода окно река нога гора кофе экран подарок перевод проверка коллега корона",
            "min_wpm": 18,
            "star2_wpm": 25,
            "star3_wpm": 33,
            "max_errors": 4,
        },
    },
    {
        "id": "top-middle",
        "number": 5,
        "stage_id": "top-row",
        "title": "Top Row Middle & Ring",
        "ru_title": "Верхний ряд: У, Ш, Ц, Щ",
        "new_keys": ["у", "ш", "ц", "щ"],
        "description": "Use your middle fingers for У and Ш, and ring fingers for Ц and Щ.",
        "tip": "Notice the symmetry: left middle reaches up from В to У, right middle from Л to Ш.",
        "exercises": [
            {
                "title": "Middle & Ring Reaches",
                "text": "ву лш ыц дщ уш цщ вув лшл ыцы дщд цу шщ уш цщ ву лш ыц дщ",
            },
            {
                "title": "Common Top-Row Words",
                "text": "рука друг круг луна урок душ душа груша каша шапка школа шкаф цена",
            },
            {
                "title": "Consonant Clusters",
                "text": "щенок щука роща щека щепка огурец перец колодец дворец кружка ложка",
            },
            {
                "title": "Flowing Practice",
                "text": "друг дал урок рука на кружка прогулка на лужа школа шапка пушка журнал",
            },
        ],
        "exam": {
            "title": "Top Middle & Ring Beat Exam",
            "text": "рука друг круг луна урок груша шапка школа щенок щука роща огурец перец дворец кружка ложка журнал",
            "min_wpm": 19,
            "star2_wpm": 26,
            "star3_wpm": 34,
            "max_errors": 4,
        },
    },
    {
        "id": "top-outer",
        "number": 6,
        "stage_id": "top-row",
        "title": "Top Row Outer",
        "ru_title": "Верхний ряд: Й, З, Х, Ъ",
        "new_keys": ["й", "з", "х", "ъ"],
        "description": "Finish the top row with pinky reaches: Й on the left, and З, Х, Ъ on the right.",
        "tip": "Ъ (hard sign) is rare but important—practice reaching smoothly with your right pinky.",
        "exercises": [
            {
                "title": "Pinky Reaches (Й, З, Х, Ъ)",
                "text": "фй жз жх жъ йз хъ фйф жзж жхж жъж йзхъ зхъй фй жз жх жъ",
            },
            {
                "title": "Words with Й, З, Х",
                "text": "край рой герой район урожай закон звонок глаз роза гроза завод воздух холод",
            },
            {
                "title": "Words with Ъ & Adjectives",
                "text": "въезд разъезд подъехал въехал разъехал хорошо выход поход новый родной важный",
            },
            {
                "title": "Upper + Home Row Fluency",
                "text": "герой подъехал на завод прохладный воздух гроза ушла хорошо на душе родной край",
            },
        ],
        "exam": {
            "title": "Full Top Row Beat Exam",
            "text": "герой край район урожай закон звонок глаз роза гроза завод воздух холод въезд подъехал хорошо родной край",
            "min_wpm": 20,
            "star2_wpm": 27,
            "star3_wpm": 35,
            "max_errors": 4,
        },
    },
    # --- STAGE 3: BOTTOM ROW & Ё ---
    {
        "id": "bottom-index",
        "number": 7,
        "stage_id": "bottom-row",
        "title": "Bottom Row Index",
        "ru_title": "Нижний ряд: М, И, Т, Ь",
        "new_keys": ["м", "и", "т", "ь"],
        "description": "Drop your index fingers down to М and И on the left, and Т and Ь on the right.",
        "tip": "М, И, and Т are ultra-frequent letters—keep your wrists steady instead of shifting your whole hand.",
        "exercises": [
            {
                "title": "Downward Index Reaches",
                "text": "ам аи от оь ма иа то ьо мить тьим ми ть им ти ам аи от оь",
            },
            {
                "title": "Essential Vocabulary",
                "text": "мир дом том мама зима книга утро день тетрадь картина привет машина кино",
            },
            {
                "title": "Soft Sign (Ь) Practice",
                "text": "огонь конь тень жизнь путь дверь зверь медведь дождь царь фонарь апрель",
            },
            {
                "title": "Natural Phrases",
                "text": "привет мама тихий день мирный город ветер и туман новый фильм и театр",
            },
        ],
        "exam": {
            "title": "Bottom Index Beat Exam",
            "text": "привет мир дом мама зима книга утро день тетрадь картина машина огонь конь жизнь путь дверь дождь фонарь",
            "min_wpm": 21,
            "star2_wpm": 28,
            "star3_wpm": 36,
            "max_errors": 3,
        },
    },
    {
        "id": "bottom-middle",
        "number": 8,
        "stage_id": "bottom-row",
        "title": "Bottom Row Middle & Ring",
        "ru_title": "Нижний ряд: С, Б, Ч, Ю",
        "new_keys": ["с", "б", "ч", "ю"],
        "description": "Reach downward with middle fingers for С and Б, and ring fingers for Ч and Ю.",
        "tip": "Keep your index fingers anchored near А and О so your hand doesn't drift off the home row.",
        "exercises": [
            {
                "title": "Middle & Ring Downward",
                "text": "вс лб ыч дю сб чю всв лбл ычы дюд сч бю вс лб ыч дю",
            },
            {
                "title": "Everyday Words",
                "text": "снег лес сад слово спасибо работа библиотека час человек вечер люди ключ юг",
            },
            {
                "title": "Words with Б, Ч, Ю",
                "text": "берег корабль письмо учебник чашка хлеб собака бабочка рюкзак блюдо меню уют",
            },
            {
                "title": "Balanced Sentences",
                "text": "большой корабль идет на север чистый снег и тихий лес спасибо за чудесный вечер",
            },
        ],
        "exam": {
            "title": "Bottom Middle & Ring Beat Exam",
            "text": "снег лес сад слово спасибо работа человек вечер люди ключ берег корабль письмо чашка хлеб рюкзак уют",
            "min_wpm": 22,
            "star2_wpm": 30,
            "star3_wpm": 38,
            "max_errors": 3,
        },
    },
    {
        "id": "bottom-outer",
        "number": 9,
        "stage_id": "bottom-row",
        "title": "Bottom Row Outer & Ё",
        "ru_title": "Полный алфавит: Я, Ё",
        "new_keys": ["я", "ё"],
        "description": "Master Я with your left pinky and Ё in the top-left corner to unlock all 33 Russian letters.",
        "tip": "Always type Ё when it is shown—building this habit early makes your Russian typing crisp and accurate.",
        "exercises": [
            {
                "title": "Left Pinky Я & Ё",
                "text": "фя фё яё ёя фяф фёф яма яд ёж ёлка всё ещё моё твоё яё",
            },
            {
                "title": "Words with Я",
                "text": "яблоко земля семья время история россия язык память друзья деревня январь февраль",
            },
            {
                "title": "Words with Ё",
                "text": "ёлка ёжик звёзды всё ещё приём полёт мёд лёд тёплый зелёный чёрный жёлтый берёза",
            },
            {
                "title": "Full 33-Letter Alphabet Flow",
                "text": "вся семья любит тёплый мёд зелёная берёза и звёзды над землёй друзья помнят всё",
            },
        ],
        "exam": {
            "title": "33-Letter Alphabet Beat Exam",
            "text": "яблоко земля семья время история россия язык память друзья ёлка ёжик звёзды полёт тёплый мёд берёза всё ещё",
            "min_wpm": 23,
            "star2_wpm": 31,
            "star3_wpm": 40,
            "max_errors": 3,
        },
    },
    # --- STAGE 4: MODIFIERS, PUNCTUATION & NUMBERS ---
    {
        "id": "capitals",
        "number": 10,
        "stage_id": "modifiers",
        "title": "Capital Letters (Shift)",
        "ru_title": "Заглавные буквы (Shift)",
        "new_keys": ["Shift"],
        "description": "Use the opposite-hand Shift key: hold Right Shift for left-hand letters and Left Shift for right-hand letters.",
        "tip": "Never use Caps Lock for single capital letters—opposite-hand Shift is much faster and more ergonomic.",
        "exercises": [
            {
                "title": "Russian Cities & Geography",
                "text": "Москва Санкт Петербург Казань Новосибирск Байкал Волга Сибирь Урал Кавказ Россия",
            },
            {
                "title": "Names & Writers",
                "text": "Пушкин Толстой Чехов Достоевский Гоголь Булгаков Чайковский Гагарин Анна Иван Елена",
            },
            {
                "title": "Capitalized Phrases",
                "text": "Доброе утро Привет друзья Россия огромная страна Волга течёт к морю Москва никогда не спит",
            },
        ],
        "exam": {
            "title": "Shift Capitals Beat Exam",
            "text": "Москва Казань Байкал Волга Сибирь Пушкин Толстой Чехов Гагарин Анна Иван Доброе утро друзья Россия огромная страна",
            "min_wpm": 24,
            "star2_wpm": 32,
            "star3_wpm": 41,
            "max_errors": 3,
        },
    },
    {
        "id": "punctuation",
        "number": 11,
        "stage_id": "modifiers",
        "title": "Punctuation Marks",
        "ru_title": "Знаки препинания",
        "new_keys": [".", ",", "!", "?", "-", ":", ";"],
        "description": "On PC Russian ЙЦУКЕН, period (.) is the / key and comma (,) is Shift + /. Learn ! ? : ; on the number row.",
        "tip": "Notice how Russian puts both period and comma on the same bottom-right key—right pinky handles both!",
        "exercises": [
            {
                "title": "Periods & Commas",
                "text": "Утро, солнце, свежий воздух. Весна пришла, и снег тает. Я учусь печатать быстро, ровно, красиво.",
            },
            {
                "title": "Questions & Exclamations",
                "text": "Привет! Как дела? Всё отлично! Ты уже умеешь печатать вслепую? Да, это очень удобно!",
            },
            {
                "title": "Dashes, Colons & Semicolons",
                "text": "Мой план: уроки, практика, отдых. Книга - лучший друг; знания - настоящая сила.",
            },
        ],
        "exam": {
            "title": "Punctuation Beat Exam",
            "text": "Привет! Как дела? Утро, солнце, свежий воздух. Мой план: уроки, ритм, победа; шаг за шагом - к вершине!",
            "min_wpm": 25,
            "star2_wpm": 33,
            "star3_wpm": 42,
            "max_errors": 3,
        },
    },
    {
        "id": "numbers",
        "number": 12,
        "stage_id": "modifiers",
        "title": "Numbers & Symbols",
        "ru_title": "Цифры и символы",
        "new_keys": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "№", "%"],
        "description": "Reach smoothly to the top number row and shifted symbols like № (Shift+3), % (Shift+5), and parentheses.",
        "tip": "Keep your eyes on the screen and return to the home row after each number group.",
        "exercises": [
            {
                "title": "Digit Groups",
                "text": "123 456 789 010 2026 1995 365 24 60 100 50 75 18 42 987 654 321",
            },
            {
                "title": "Dates, Times & Counts",
                "text": "Встреча в 10:30, кабинет № 14. В году 12 месяцев и 365 дней. Скидка 25% до 31 декабря.",
            },
            {
                "title": "Quotes & Parentheses",
                "text": "Поезд № 7 (Москва - Казань) отправляется в 18:45. Книга \"Война и мир\" (1869) имеет 4 тома.",
            },
        ],
        "exam": {
            "title": "Numbers & Symbols Beat Exam",
            "text": "Рейс № 24 (Москва - Сочи) вылетает в 09:30. В зале 150 мест, скидка 20% до 31 мая 2026 года!",
            "min_wpm": 25,
            "star2_wpm": 33,
            "star3_wpm": 42,
            "max_errors": 3,
        },
    },
    # --- STAGE 5: FULL KEYBOARD MASTERY ---
    {
        "id": "common-words",
        "number": 13,
        "stage_id": "mastery",
        "title": "High-Frequency Words",
        "ru_title": "Частые слова",
        "new_keys": [],
        "description": "Drill the most frequent Russian words and everyday phrases to build automatic speed and cadence.",
        "tip": "Aim for steady rhythm rather than bursts of speed—smooth typing is fast typing.",
        "exercises": [
            {
                "title": "Core High-Frequency Set",
                "text": "это быть весь этот человек время дело жизнь день рука работа слово место лицо друг глаз",
            },
            {
                "title": "Verbs & Connectors",
                "text": "сказать говорить знать стать видеть хотеть думать сделать можно нужно очень только через после",
            },
            {
                "title": "Everyday Sentences",
                "text": "Сегодня хороший день для новой работы. Каждый шаг приближает тебя к цели, если ты не сдаёшься.",
            },
        ],
        "exam": {
            "title": "Speed Vocabulary Beat Exam",
            "text": "Каждый день приносит новое дело и новые знания. Человек может сделать очень много, когда работает спокойно и уверенно.",
            "min_wpm": 28,
            "star2_wpm": 36,
            "star3_wpm": 45,
            "max_errors": 3,
        },
    },
    {
        "id": "proverbs",
        "number": 14,
        "stage_id": "mastery",
        "title": "Russian Proverbs",
        "ru_title": "Пословицы и поговорки",
        "new_keys": [],
        "description": "Practice classic Russian proverbs combining full vocabulary, capitals, and punctuation.",
        "tip": "Read one word ahead of your cursor to keep your fingers moving continuously.",
        "exercises": [
            {
                "title": "Wisdom of Patience",
                "text": "Тише едешь - дальше будешь. Терпение и труд всё перетрут. Поспешишь - людей насмешишь.",
            },
            {
                "title": "Learning & Skill",
                "text": "Век живи - век учись. Повторение - мать учения. Дело мастера боится, а глаза боятся - руки делают.",
            },
            {
                "title": "Friendship & Time",
                "text": "Не имей сто рублей, а имей сто друзей. Делу время, потехе час. Семь раз отмерь, один раз отрежь.",
            },
        ],
        "exam": {
            "title": "Russian Proverbs Beat Exam",
            "text": "Тише едешь - дальше будешь. Век живи - век учись. Терпение и труд всё перетрут, а делу время - потехе час!",
            "min_wpm": 30,
            "star2_wpm": 38,
            "star3_wpm": 48,
            "max_errors": 3,
        },
    },
    {
        "id": "full-passages",
        "number": 15,
        "stage_id": "mastery",
        "title": "Full Keyboard Fluency",
        "ru_title": "Полная клавиатура",
        "new_keys": [],
        "description": "Type complete Russian paragraphs with capitals, punctuation, ё, and numbers to prove full mastery.",
        "tip": "Maintain 95%+ accuracy; speed naturally climbs once errors drop.",
        "exercises": [
            {
                "title": "Morning in the City",
                "text": "Ранним утром город ещё спит. Тихие улицы постепенно наполняются светом, запахом свежего кофе и лёгким ветерком. Начинается новый день!",
            },
            {
                "title": "The Art of Touch Typing",
                "text": "Слепая печать экономит десятки часов каждый месяц. Когда пальцы сами находят нужные клавиши, вы думаете только о смысле текста, а не о клавиатуре.",
            },
            {
                "title": "Final Mastery Challenge",
                "text": "Поздравляем! Вы прошли все 15 уроков русской раскладки ЙЦУКЕН. Продолжайте тренироваться по 10-15 минут в день, и ваша скорость легко достигнет 60 слов в минуту!",
            },
        ],
        "exam": {
            "title": "Grand Graduation Beat Exam",
            "text": "Финальный экзамен! Ранним утром город просыпается, и ваши пальцы легко летят по клавишам ЙЦУКЕН. 15 уроков позади - впереди свободная и быстрая печать!",
            "min_wpm": 32,
            "star2_wpm": 42,
            "star3_wpm": 52,
            "max_errors": 3,
        },
    },
]


LESSON_BY_ID: Dict[str, Dict[str, Any]] = {lesson["id"]: lesson for lesson in LESSONS}


# Curated Russian word bank for dynamic weak-keys drills
DRILL_WORDS: List[str] = [
    "арбуз", "берёза", "ветер", "город", "дорога", "ежик", "ёлка", "жизнь", "звезда",
    "история", "йогурт", "книга", "любовь", "москва", "небо", "облако", "привет", "работа",
    "солнце", "тетрадь", "учитель", "фонарь", "хорошо", "цветок", "человек", "школа", "щука",
    "подъезд", "рынок", "дверь", "экран", "юность", "яблоко", "вода", "жара", "флаг",
    "кофе", "окно", "река", "гора", "нога", "рука", "друг", "луна", "урок", "груша",
    "шапка", "щенок", "роща", "огурец", "перец", "край", "герой", "район", "закон", "воздух",
    "холод", "выход", "въезд", "мама", "зима", "утро", "день", "машина", "музыка", "огонь",
    "дождь", "снег", "слово", "спасибо", "библиотека", "вечер", "люди", "ключ", "север", "берег",
    "корабль", "письмо", "чашка", "хлеб", "собака", "бабочка", "рюкзак", "блюдо", "уют", "земля",
    "семья", "время", "язык", "друзья", "звёзды", "полёт", "тёплый", "зелёный", "чёрный", "жёлтый",
    "самолёт", "ёжик", "всё", "ещё", "приём", "мёд", "лёд", "счастье", "мечта", "тишина",
    "трамвай", "метро", "картина", "минута", "театр", "магазин", "погода", "дерево", "корова",
    "подарок", "перевод", "проверка", "правда", "пожар", "повар", "провод", "подвал", "флора",
    "жажда", "лыжа", "вывод", "довод", "радар", "эпоха", "эра", "эхо", "цирк", "цепь",
    "щётка", "щит", "чудо", "чай", "юг", "юмор", "якорь", "январь", "февраль", "апрель",
    "сентябрь", "октябрь", "ноябрь", "декабрь", "объект", "субъект", "разъезд", "отъезд",
]


def get_curriculum() -> Dict[str, Any]:
    return {
        "stages": STAGES,
        "lessons": LESSONS,
    }


def get_lesson(lesson_id: str) -> Optional[Dict[str, Any]]:
    return LESSON_BY_ID.get(lesson_id)


def get_next_lesson_id(lesson_id: str) -> Optional[str]:
    for idx, lesson in enumerate(LESSONS):
        if lesson["id"] == lesson_id and idx + 1 < len(LESSONS):
            return LESSONS[idx + 1]["id"]
    return None


def generate_weak_keys_drill(weak_chars: List[str], seed: Optional[int] = None) -> Dict[str, Any]:
    """Generate a targeted 2-exercise Russian typing drill focused on weak keys."""
    rng = random.Random(seed)
    cleaned = [c.lower() for c in weak_chars if c.strip() and len(c) == 1]
    if not cleaned:
        cleaned = ["ф", "ж", "э", "х", "ъ", "ё", "щ", "ю"]
    focus = list(dict.fromkeys(cleaned))[:6]

    # Exercise 1: Focused key + pair patterns
    patterns: List[str] = []
    for ch in focus:
        patterns.append(ch * 3)
    for _ in range(12):
        a = rng.choice(focus)
        b = rng.choice(focus)
        patterns.append(f"{a}{b}{a}")
    ex1_text = " ".join(patterns[:16])

    # Exercise 2: Real Russian words containing the weak letters
    matching_words = [
        w for w in DRILL_WORDS if any(ch in w for ch in focus)
    ]
    if len(matching_words) < 10:
        matching_words = list(set(matching_words + rng.sample(DRILL_WORDS, min(14, len(DRILL_WORDS)))))
    rng.shuffle(matching_words)
    selected_words = matching_words[:14]
    ex2_text = " ".join(selected_words)

    return {
        "id": "weak-keys-drill",
        "title": "Weak Keys Drill",
        "ru_title": "Тренировка сложных клавиш",
        "focus_keys": focus,
        "exercises": [
            {"title": "Targeted Key Patterns", "text": ex1_text},
            {"title": "Words with Your Weak Keys", "text": ex2_text},
        ],
    }
