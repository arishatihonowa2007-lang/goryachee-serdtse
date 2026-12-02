import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Горячее сердце",
    page_icon="💙",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Демо-данные ----------
if "requests" not in st.session_state:
    st.session_state.requests = [
        {
            "id": 1, "title": "Помощь в благоустройстве территории",
            "organization": "Детский сад № 12", "category": "Благоустройство",
            "place": "Новосибирск", "when": "5 декабря, 10:00",
            "description": "Помочь привести в порядок территорию учреждения.",
            "people": 5, "signed": 2, "status": "Открыта",
        },
        {
            "id": 2, "title": "Сортировка книг в библиотеке",
            "organization": "Городская библиотека",
            "category": "Помощь учреждениям", "place": "Новосибирск",
            "when": "6 декабря, 12:00",
            "description": "Помощь сотрудникам библиотеки с сортировкой книг.",
            "people": 3, "signed": 1, "status": "Открыта",
        },
        {
            "id": 3, "title": "Небольшая помощь с ремонтом",
            "organization": "Молодёжный центр",
            "category": "Мелкий ремонт", "place": "Новосибирск",
            "when": "8 декабря, 11:00",
            "description": "Помочь подготовить помещение к мероприятию.",
            "people": 4, "signed": 0, "status": "Открыта",
        },
    ]

if "joined" not in st.session_state:
    st.session_state.joined = []
if "role" not in st.session_state:
    st.session_state.role = "Студент"
if "user_name" not in st.session_state:
    st.session_state.user_name = "Александр"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = True

# ---------- Оформление ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Manrope', sans-serif; }
.stApp { background: #EAF5FC; }
[data-testid="stSidebar"] { background: #DCEFFA; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px; }
.hero {
  background: linear-gradient(120deg, #1769AA, #2796C8);
  color: white; padding: 2.2rem; border-radius: 24px; margin-bottom: 1.4rem;
}
.hero h1 { color: white; font-size: 2.5rem; margin-bottom: .35rem; }
.hero p { color: #EAF7FF; font-size: 1.05rem; margin-bottom: 0; }
.panel {
  background: white; border: 1px solid #D9EAF5; border-radius: 18px;
  padding: 1.15rem 1.25rem; margin-bottom: .8rem;
}
.tag {
  display:inline-block; background:#E4F6ED; color:#18794E; padding:4px 10px;
  border-radius:30px; font-size:.78rem; font-weight:700;
}
.small-muted { color:#668095; font-size:.9rem; }
.metric-card {
  background:white; border:1px solid #D9EAF5; border-radius:16px;
  padding:1rem 1.1rem;
}
.metric-number { color:#1769AA; font-size:1.8rem; font-weight:800; }
h1, h2, h3 { color:#153B59; }
.stButton > button {
  border-radius: 11px; border: 0; background:#1769AA; color:white;
  font-weight:700; padding:.55rem 1rem;
}
.stButton > button:hover { background:#12578F; color:white; }
div[data-testid="stForm"] {
  background:white; border:1px solid #D9EAF5; padding:1.2rem;
  border-radius:18px;
}
</style>
""", unsafe_allow_html=True)

def metric(label, value, note=""):
    st.markdown(
        f'<div class="metric-card"><div class="small-muted">{label}</div>'
        f'<div class="metric-number">{value}</div><div class="small-muted">{note}</div></div>',
        unsafe_allow_html=True
    )

def request_card(item, show_join=True):
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    left, right = st.columns([4, 1])
    with left:
        st.markdown(f"### {item['title']}")
        st.markdown(f"<span class='tag'>{item['category']}</span>", unsafe_allow_html=True)
        st.write(item["description"])
        st.markdown(
            f"<div class='small-muted'>🏢 {item['organization']} &nbsp; · &nbsp; "
            f"📍 {item['place']} &nbsp; · &nbsp; 🗓 {item['when']}</div>",
            unsafe_allow_html=True
        )
        st.caption(f"Участников: {item['signed']} из {item['people']} · Статус: {item['status']}")
    with right:
        st.write("")
        st.write("")
        if show_join:
            already = item["id"] in st.session_state.joined
            if already:
                st.button("Вы записаны ✓", key=f"joined_{item['id']}", disabled=True, use_container_width=True)
            elif item["signed"] < item["people"]:
                if st.button("Записаться", key=f"join_{item['id']}", use_container_width=True):
                    st.session_state.joined.append(item["id"])
                    item["signed"] += 1
                    st.success("Вы записаны на заявку!")
                    st.rerun()
            else:
                st.button("Мест нет", key=f"full_{item['id']}", disabled=True, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Боковая панель ----------
with st.sidebar:
    st.markdown("## 💙 Горячее сердце")
    st.caption("Волонтёрская платформа НГТУ")
    st.divider()
    page = st.radio(
        "Навигация",
        ["Главная", "Заявки", "Кабинет студента", "Кабинет учреждения", "Войти / профиль"],
        label_visibility="collapsed",
    )
    st.divider()
    st.markdown("**Демонстрационный режим**")
    st.session_state.role = st.selectbox(
        "Роль пользователя", ["Студент", "Учреждение"],
        index=0 if st.session_state.role == "Студент" else 1
    )
    st.caption("Переключайте роль, чтобы показать разные сценарии.")

# ---------- Страницы ----------
if page == "Главная":
    st.markdown("""
    <div class="hero">
      <h1>Горячее сердце 💙</h1>
      <p>Объединяем студентов и учреждения, чтобы добрые дела становились проще.</p>
    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)
    with a: metric("Открытые заявки", sum(1 for x in st.session_state.requests if x["status"] == "Открыта"), "можно присоединиться")
    with b: metric("Волонтёры записались", sum(x["signed"] for x in st.session_state.requests), "на текущие задания")
    with c: metric("Цель проекта", "80%", "заявок закрывать за 7 дней")

    st.markdown("## Как это работает")
    steps = st.columns(4)
    for col, number, title, desc in zip(
        steps, ["01", "02", "03", "04"],
        ["Учреждение", "Публикация", "Студенты", "Результат"],
        ["Описывает задачу", "Заявка появляется на платформе", "Выбирают удобный выход", "Команда помогает учреждению"]
    ):
        with col:
            st.markdown(f"""<div class="panel">
            <div class="metric-number">{number}</div><b>{title}</b>
            <p class="small-muted">{desc}</p></div>""", unsafe_allow_html=True)

    st.markdown("## Актуальные заявки")
    for item in st.session_state.requests[:2]:
        request_card(item)

elif page == "Заявки":
    st.title("Заявки на волонтёрство")
    st.write("Выберите задачу, которая вам подходит, и присоединяйтесь к команде.")
    search = st.text_input("Поиск по названию или учреждению", placeholder="Например, библиотека")
    categories = ["Все категории"] + sorted(set(x["category"] for x in st.session_state.requests))
    category = st.selectbox("Категория", categories)
    filtered = st.session_state.requests
    if search:
        filtered = [x for x in filtered if search.lower() in (x["title"] + x["organization"]).lower()]
    if category != "Все категории":
        filtered = [x for x in filtered if x["category"] == category]
    if not filtered:
        st.info("По вашему запросу ничего не найдено.")
    for item in filtered:
        request_card(item)

elif page == "Кабинет студента":
    st.title("Кабинет студента")
    st.markdown(f"Здравствуйте, **{st.session_state.user_name}!**")
    st.info("Здесь отображаются заявки, на которые вы записались.")
    joined_items = [x for x in st.session_state.requests if x["id"] in st.session_state.joined]
    if joined_items:
        for item in joined_items:
            request_card(item, show_join=False)
    else:
        st.markdown('<div class="panel">Пока вы не записались ни на одну заявку. Перейдите в раздел «Заявки», чтобы выбрать волонтёрское задание.</div>', unsafe_allow_html=True)
    st.markdown("### Мои достижения")
    st.write(f"Записей на волонтёрские выходы: **{len(joined_items)}**")
    st.caption("В реальной версии здесь можно отображать подтверждённые часы и благодарности.")

elif page == "Кабинет учреждения":
    st.title("Кабинет учреждения")
    st.write("Создайте заявку, чтобы найти студентов-волонтёров.")
    with st.form("new_request_form", clear_on_submit=True):
        title = st.text_input("Название задачи", placeholder="Например, помощь в библиотеке")
        organization = st.text_input("Название учреждения", placeholder="Например, библиотека № 1")
        category = st.selectbox("Категория", ["Благоустройство", "Мелкий ремонт", "Помощь учреждениям", "Другое"])
        place = st.text_input("Место проведения", value="Новосибирск")
        when = st.text_input("Дата и время", placeholder="Например, 12 декабря, 10:00")
        description = st.text_area("Описание задачи", placeholder="Опишите, какая помощь требуется...")
        people = st.number_input("Сколько волонтёров нужно?", min_value=1, max_value=50, value=3)
        submitted = st.form_submit_button("Опубликовать заявку")
    if submitted:
        if title.strip() and organization.strip() and description.strip():
            new_id = max([x["id"] for x in st.session_state.requests], default=0) + 1
            st.session_state.requests.insert(0, {
                "id": new_id, "title": title.strip(), "organization": organization.strip(),
                "category": category, "place": place.strip() or "Не указано",
                "when": when.strip() or "Дата уточняется", "description": description.strip(),
                "people": int(people), "signed": 0, "status": "Открыта",
            })
            st.success("Заявка опубликована и появилась в общем списке!")
            st.rerun()
        else:
            st.error("Заполните название задачи, учреждение и описание.")
    st.markdown("## Опубликованные заявки")
    for item in st.session_state.requests:
        if item["organization"]:
            request_card(item, show_join=False)

elif page == "Войти / профиль":
    st.title("Вход и профиль")
    st.markdown('<div class="panel">Это демонстрационный вход. Настоящая регистрация и хранение паролей в макете не используются.</div>', unsafe_allow_html=True)
    with st.form("profile_form"):
        name = st.text_input("Ваше имя", value=st.session_state.user_name)
        role = st.selectbox("Я представляю", ["Студент", "Учреждение"], index=0 if st.session_state.role == "Студент" else 1)
        ok = st.form_submit_button("Сохранить профиль")
    if ok:
        st.session_state.user_name = name.strip() or "Пользователь"
        st.session_state.role = role
        st.success("Профиль обновлён для демонстрации.")
        st.rerun()
    st.markdown("### Данные демонстрационного профиля")
    st.write(f"**Имя:** {st.session_state.user_name}")
    st.write(f"**Роль:** {st.session_state.role}")

st.divider()
st.caption("«Горячее сердце» — демонстрационный макет волонтёрской платформы НГТУ. Данные хранятся только в текущей сессии приложения.")
