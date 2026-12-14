# -*- coding: utf-8 -*-
"""
Тренажёр по этнической географии (2 курс, бакалавриат).
Тема: «Этнические процессы».
GUI на tkinter: карточка вопроса с кнопками -> карточка ответа с пояснением -> следующий вопрос.
"""

import tkinter as tk
from tkinter import font as tkfont

# ----------------------------- ЦВЕТОВАЯ СХЕМА -----------------------------
BG        = "#eef2f7"   # фон окна
CARD_BG   = "#ffffff"   # фон карточки
TITLE_FG  = "#1f3a5f"   # заголовки
TEXT_FG   = "#22303c"   # основной текст
MUTED_FG  = "#6b7c8f"   # второстепенный текст
BTN_BG    = "#ffffff"   # кнопка варианта
BTN_HOVER = "#dbe7f5"   # наведение
BTN_ACTIVE= "#c5d8ee"   # нажатие
ACCENT    = "#2e6db4"   # акцент (кнопка далее)
ACCENT_HV = "#255a96"
OK_BG     = "#e3f5e7"   # верно
OK_FG     = "#1e6b34"
ERR_BG    = "#fdeaea"   # неверно
ERR_FG    = "#a12a2a"
EXP_BG    = "#f4f7fb"   # блок пояснения

LETTERS = ["а", "б", "в", "г"]

# ----------------------------- ДАННЫЕ -------------------------------------
QUESTIONS = [
    {
        "question": "Какой источник считается самым точным и надёжным для оценки численности этносов?",
        "options": [
            "Опросы общественного мнения",
            "Переписи населения",
            "Церковные и приходские книги",
            "Данные органов регистрации актов",
        ],
        "correct": 1,
        "explanation": (
            "Переписи населения дают сплошной, регулярный и законодательно закреплённый учёт "
            "жителей страны. Только они позволяют охватить всё население, а не отдельные группы, "
            "как опросы, и фиксируют этническую принадлежность систематически. Церковные книги "
            "и акты гражданского состояния отражают лишь отдельные события (рождения, браки) "
            "и не охватывают всё население, поэтому для оценки численности этносов они менее надёжны."
        ),
    },
    {
        "question": "Что вместо этнической принадлежности фиксируется в переписи Индии?",
        "options": [
            "Расовые признаки жителей",
            "Страна рождения родителей",
            "Владение языками",
            "Религиозная конфессия",
        ],
        "correct": 2,
        "explanation": (
            "В Индии этническая принадлежность в переписи прямо не фиксируется: учёт ведётся "
            "по владению языками. Язык — важный, но лишь косвенный признак этнической общности, "
            "поэтому по индийским данным можно оценивать этническую структуру только приблизительно."
        ),
    },
    {
        "question": "Почему сведения переписей разных стран трудно сравнивать между собой?",
        "options": [
            "В странах учитывают разные признаки",
            "Переписи проводятся лишь раз в столетие",
            "Численность этносов нельзя установить в принципе",
            "Итоги переписей засекречены почти везде",
        ],
        "correct": 0,
        "explanation": (
            "Каждая страна сама определяет, какой признак фиксировать: этническую принадлежность "
            "по самоидентификации, гражданство, страну происхождения, расу, язык или племенную "
            "принадлежность. Поэтому сведения о «народах» в разных странах описывают разные "
            "категории населения, и прямое сравнение становится некорректным."
        ),
    },
    {
        "question": "Какие этносы преобладают в мире по доле в населении Земли?",
        "options": [
            "Малочисленные народы менее 1 млн человек",
            "Этносы, находящиеся на грани исчезновения",
            "Крупные и сверхкрупные",
            "Народы средней численности до миллиона",
        ],
        "correct": 2,
        "explanation": (
            "На крупные и сверхкрупные этносы приходится основная часть населения Земли: "
            "этносы численностью свыше 50 млн человек составляют более половины мирового "
            "населения, а свыше 10 млн — около четырёх пятых. Малочисленные народы, напротив, "
            "в сумме дают небольшую долю населения планеты."
        ),
    },
    {
        "question": "Как изменилось число этносов-миллионеров с 1961 по 2021 г.?",
        "options": [
            "Осталось практически неизменным",
            "Заметно выросло",
            "Сократилось из-за ассимиляции",
            "Колебалось без определённой тенденции",
        ],
        "correct": 1,
        "explanation": (
            "Число этносов-миллионеров выросло примерно в 1,6 раза. Это объясняется прежде всего "
            "демографическим взрывом в развивающихся странах: быстрый естественный прирост "
            "увеличивает численность народов, которые ранее не достигали миллиона человек."
        ),
    },
    {
        "question": "Какой процесс служит важным фактором роста численности крупных этносов за счёт малых?",
        "options": [
            "Внутренняя миграция в города",
            "Принудительные переселения народов",
            "Эмиграция в соседние страны",
            "Этническая ассимиляция",
        ],
        "correct": 3,
        "explanation": (
            "Крупные этносы часто выступают ассимиляторами более малых народов: малые группы "
            "постепенно усваивают стереотипы поведения, язык и традиции доминирующего этноса, "
            "а затем и вступают с ним в экзогамные браки. В результате численность крупного "
            "этноса растёт за счёт включения представителей малых народов."
        ),
    },
    {
        "question": "Что показывает сравнение крупнейших этносов в 1961 и 2019 гг. для народов экономически развитых стран?",
        "options": [
            "Устойчивый рост их рейтинговых мест",
            "Полную стабильность их положения",
            "Снижение рейтинговых мест",
            "Их полное исчезновение из таблицы",
        ],
        "correct": 2,
        "explanation": (
            "Из-за демографического взрыва в развивающихся странах их этносы растут быстрее, "
            "поэтому крупнейшие народы развитых стран постепенно опускаются в мировом рейтинге. "
            "Например, немцы, итальянцы и англичане за рассматриваемый период заметно потеряли "
            "свои позиции, хотя сами по себе не исчезли."
        ),
    },
    {
        "question": "Что главным образом объясняет рост доли этносов развивающихся стран?",
        "options": [
            "Расширение территорий их государств",
            "Массовое переселение в Европу",
            "Колониальные завоевания прошлых веков",
            "Высокий естественный прирост",
        ],
        "correct": 3,
        "explanation": (
            "Динамика численности этноса зависит от естественного движения и ассимиляции. "
            "В развивающихся странах именно высокий естественный прирост обеспечивает быстрый "
            "рост численности и, соответственно, увеличение доли этих этносов в населении мира."
        ),
    },
    {
        "question": "В какой части света живёт больше всего этносов численностью свыше 50 млн человек?",
        "options": [
            "В Азии",
            "В Европе",
            "В Африке",
            "В Америке",
        ],
        "correct": 0,
        "explanation": (
            "Азия — самый густонаселённый регион мира, где сосредоточено большинство "
            "сверхкрупных этносов: китайцы, хиндустанцы, бенгальцы, панджабцы, бихарцы, "
            "яванцы и другие. Поэтому именно на Азию приходится основная часть народов "
            "численностью свыше 50 млн человек."
        ),
    },
    {
        "question": "Что главным образом привело к резкому сокращению численности русских после 1990 г.?",
        "options": [
            "Массовая эмиграция в страны Азии",
            "Депопуляция",
            "Смена методики подсчёта этносов",
            "Утрата национальной самоидентификации",
        ],
        "correct": 1,
        "explanation": (
            "Русские, занимавшие в 1990 г. пятое место среди крупнейших этносов мира, "
            "сократили численность прежде всего из-за депопуляции — устойчивого превышения "
            "смертности над рождаемостью. Это естественно-демографическая причина, а не "
            "изменение методик учёта или массовый выезд в Азию."
        ),
    },
]


# ----------------------------- ПРИЛОЖЕНИЕ --------------------------------
class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Тренажёр: Этнические процессы")
        self.geometry("820x620")
        self.minsize(680, 520)
        self.configure(bg=BG)

        self.f_title = tkfont.Font(family="Helvetica", size=18, weight="bold")
        self.f_q     = tkfont.Font(family="Helvetica", size=14, weight="bold")
        self.f_btn   = tkfont.Font(family="Helvetica", size=12)
        self.f_text  = tkfont.Font(family="Helvetica", size=12)
        self.f_small = tkfont.Font(family="Helvetica", size=10)

        self.index = 0
        self.score = 0
        self._build_header()
        self._build_body()
        self.show_question()

    # --- статичная шапка ---
    def _build_header(self):
        header = tk.Frame(self, bg=TITLE_FG)
        header.pack(fill="x")
        tk.Label(
            header, text="Этнические процессы",
            font=self.f_title, bg=TITLE_FG, fg="white", pady=14
        ).pack()
        tk.Label(
            header, text="Этническая география · 2 курс бакалавриата",
            font=self.f_small, bg=TITLE_FG, fg="#c9d8ea", pady=0
        ).pack(pady=(0, 10))

    # --- контейнер для карточек ---
    def _build_body(self):
        self.body = tk.Frame(self, bg=BG)
        self.body.pack(fill="both", expand=True, padx=24, pady=18)

    def _clear_body(self):
        for w in self.body.winfo_children():
            w.destroy()

    # --- вспомогательное: карточка ---
    def _make_card(self):
        card = tk.Frame(self.body, bg=CARD_BG, bd=0,
                        highlightthickness=1, highlightbackground="#d3dde8")
        card.pack(fill="both", expand=True)
        return card

    # --- экран вопроса ---
    def show_question(self):
        self._clear_body()
        q = QUESTIONS[self.index]

        card = self._make_card()

        top = tk.Frame(card, bg=CARD_BG)
        top.pack(fill="x", padx=28, pady=(22, 8))
        tk.Label(
            top, text=f"Вопрос {self.index + 1} из {len(QUESTIONS)}",
            font=self.f_small, bg=CARD_BG, fg=MUTED_FG
        ).pack(anchor="w")
        tk.Label(
            top, text=q["question"], font=self.f_q, bg=CARD_BG, fg=TEXT_FG,
            wraplength=740, justify="left"
        ).pack(anchor="w", pady=(8, 0))

        # варианты
        opts = tk.Frame(card, bg=CARD_BG)
        opts.pack(fill="x", padx=28, pady=16)

        for i, text in enumerate(q["options"]):
            self._make_option_button(opts, i, text)

    def _make_option_button(self, parent, idx, text):
        b = tk.Button(
            parent,
            text=f"   {LETTERS[idx]})   {text}",
            font=self.f_btn, anchor="w", justify="left",
            bg=BTN_BG, fg=TEXT_FG, activebackground=BTN_ACTIVE,
            relief="flat", bd=0, padx=14, pady=12, cursor="hand2",
            wraplength=680,
            command=lambda: self.answer(idx),
        )
        b.pack(fill="x", pady=6)
        b.bind("<Enter>", lambda e, w=b: w.configure(bg=BTN_HOVER))
        b.bind("<Leave>", lambda e, w=b: w.configure(bg=BTN_BG))
        # рамка-подложка
        b.configure(highlightthickness=1, highlightbackground="#d3dde8")

    # --- экран ответа ---
    def answer(self, chosen):
        q = QUESTIONS[self.index]
        correct = q["correct"]
        is_ok = chosen == correct
        if is_ok:
            self.score += 1

        self._clear_body()
        card = self._make_card()

        # заголовок результата
        res_frame = tk.Frame(card, bg=OK_BG if is_ok else ERR_BG)
        res_frame.pack(fill="x")
        tk.Label(
            res_frame,
            text="✔  Верно!" if is_ok else "✘  Неверно",
            font=self.f_q, bg=OK_BG if is_ok else ERR_BG,
            fg=OK_FG if is_ok else ERR_FG, pady=14
        ).pack(anchor="w", padx=28)

        # тело
        body = tk.Frame(card, bg=CARD_BG)
        body.pack(fill="both", expand=True, padx=28, pady=18)

        tk.Label(
            body, text=q["question"], font=self.f_q, bg=CARD_BG, fg=TEXT_FG,
            wraplength=740, justify="left"
        ).pack(anchor="w", pady=(0, 12))

        # правильный ответ
        tk.Label(
            body,
            text=f"Правильный ответ:  {LETTERS[correct]})  {q['options'][correct]}",
            font=self.f_text, bg=CARD_BG, fg=OK_FG, justify="left",
            wraplength=740
        ).pack(anchor="w", pady=(0, 6))

        # если ошибся — показать выбранный
        if not is_ok:
            tk.Label(
                body,
                text=f"Ваш ответ:  {LETTERS[chosen]})  {q['options'][chosen]}",
                font=self.f_text, bg=CARD_BG, fg=ERR_FG, justify="left",
                wraplength=740
            ).pack(anchor="w", pady=(0, 6))

        # блок пояснения
        exp = tk.Frame(body, bg=EXP_BG, highlightthickness=1,
                       highlightbackground="#d9e3ee")
        exp.pack(fill="x", pady=(14, 0))
        tk.Label(
            exp, text="Пояснение", font=self.f_small,
            bg=EXP_BG, fg=MUTED_FG
        ).pack(anchor="w", padx=16, pady=(10, 0))
        tk.Label(
            exp, text=q["explanation"], font=self.f_text,
            bg=EXP_BG, fg=TEXT_FG, wraplength=700, justify="left"
        ).pack(anchor="w", padx=16, pady=(4, 12))

        # кнопка далее
        is_last = self.index == len(QUESTIONS) - 1
        btn = tk.Button(
            card,
            text="Завершить" if is_last else "Следующий вопрос  →",
            font=self.f_btn, bg=ACCENT, fg="white",
            activebackground=ACCENT_HV, activeforeground="white",
            relief="flat", bd=0, padx=22, pady=12, cursor="hand2",
            command=self.finish if is_last else self.next_question,
        )
        btn.pack(pady=18)
        btn.bind("<Enter>", lambda e: btn.configure(bg=ACCENT_HV))
        btn.bind("<Leave>", lambda e: btn.configure(bg=ACCENT))

    def next_question(self):
        self.index += 1
        self.show_question()

    # --- финальный экран ---
    def finish(self):
        self._clear_body()
        card = self._make_card()

        total = len(QUESTIONS)
        percent = round(100 * self.score / total)

        tk.Label(
            card, text="Результат", font=self.f_title,
            bg=CARD_BG, fg=TITLE_FG, pady=30
        ).pack()

        tk.Label(
            card, text=f"{self.score} из {total}",
            font=tkfont.Font(family="Helvetica", size=34, weight="bold"),
            bg=CARD_BG, fg=ACCENT
        ).pack()

        tk.Label(
            card, text=f"Верных ответов: {percent}%",
            font=self.f_text, bg=CARD_BG, fg=TEXT_FG
        ).pack(pady=(6, 24))

        # словесная оценка
        if percent >= 90:
            verdict = "Отличный результат — материал усвоен."
        elif percent >= 70:
            verdict = "Хороший результат, есть небольшие пробелы."
        elif percent >= 50:
            verdict = "Удовлетворительно: стоит повторить ключевые понятия."
        else:
            verdict = "Пока слабо: рекомендуется вернуться к главе и пройти тренажёр снова."

        tk.Label(
            card, text=verdict, font=self.f_text, bg=CARD_BG, fg=MUTED_FG,
            wraplength=640, justify="center"
        ).pack(pady=(0, 30))

        btn = tk.Button(
            card, text="↻  Пройти заново",
            font=self.f_btn, bg=ACCENT, fg="white",
            activebackground=ACCENT_HV, activeforeground="white",
            relief="flat", bd=0, padx=24, pady=12, cursor="hand2",
            command=self.restart,
        )
        btn.pack(pady=(0, 20))

    def restart(self):
        self.index = 0
        self.score = 0
        self.show_question()


if __name__ == "__main__":
    app = QuizApp()
    app.mainloop()