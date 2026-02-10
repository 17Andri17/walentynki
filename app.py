import streamlit as st
import time
from datetime import datetime
import random
from streamlit.components.v1 import html

# Konfiguracja strony
st.set_page_config(
    page_title="💜💙🩷💚 - Walentynki",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inicjalizacja stanów sesji
if 'hearts' not in st.session_state:
    st.session_state.hearts = [0, 0, 0, 0]  # 4 serduszka, każde ma 5 stanów (0-4)
if 'puzzle_solved' not in st.session_state:
    st.session_state.puzzle_solved = False
if 'show_flowers' not in st.session_state:
    st.session_state.show_flowers = True
if 'name' not in st.session_state:
    st.session_state.name = "Kochanie"

# Data początkowa miłości
LOVE_START = datetime(2021, 5, 24, 19, 0, 0)

# Funkcje pomocnicze
def calculate_love_time():
    """Oblicza czas od daty początkowej"""
    now = datetime.now()
    delta = now - LOVE_START
    
    total_seconds = int(delta.total_seconds())
    total_minutes = total_seconds // 60
    total_hours = total_seconds // 3600
    total_days = delta.days
    
    years = total_days // 365
    remaining_days = total_days % 365
    months = remaining_days // 30
    days = remaining_days % 30
    
    return {
        'lata': years,
        'miesiące': months,
        'dni': days,
        'wszystkie_dni': total_days,
        'godziny': total_hours,
        'minuty': total_minutes,
        'sekundy': total_seconds
    }

# Custom CSS z animacjami
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Playfair+Display:wght@700&family=Montserrat:wght@400;600&display=swap');

body {
    background: linear-gradient(135deg, #ffe6e6 0%, #ffb6c1 100%) !important;
}

.main {
    background: transparent !important;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif;
    color: #ff4d6d;
    text-align: center;
}

h1 {
    animation: heartbeat 1.5s infinite;
    text-shadow: 3px 3px 6px rgba(255, 77, 109, 0.3);
    margin-bottom: 30px !important;
}

@keyframes heartbeat {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}

@keyframes pulse {
    0% { opacity: 0.5; transform: scale(0.8); }
    50% { opacity: 1; transform: scale(1.1); }
    100% { opacity: 0.5; transform: scale(0.8); }
}

@keyframes float {
    0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 1; }
    100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
}

/* Styl dla licznika czasu */
.time-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 20px;
    padding: 25px;
    margin: 20px auto;
    max-width: 800px;
    box-shadow: 0 10px 30px rgba(255, 77, 109, 0.2);
    text-align: center;
}

.time-row {
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 10px 0;
}

.time-box {
    background: linear-gradient(135deg, #ff4d6d, #ff758c);
    color: white;
    padding: 15px;
    border-radius: 15px;
    margin: 0 10px;
    min-width: 120px;
    box-shadow: 0 5px 15px rgba(255, 77, 109, 0.3);
}

.time-value {
    font-size: 2em;
    font-weight: bold;
    font-family: 'Montserrat', sans-serif;
}

.time-label {
    font-size: 1em;
    font-family: 'Montserrat', sans-serif;
    margin-top: 5px;
}

/* Styl dla listu miłosnego */
.love-letter {
    background: linear-gradient(135deg, #ffd6e0 0%, #ffebf0 100%);
    border: 3px solid #ff4d6d;
    border-radius: 20px;
    padding: 40px;
    font-family: 'Dancing Script', cursive;
    font-size: 1.8em;
    line-height: 1.8;
    box-shadow: 0 15px 35px rgba(255, 77, 109, 0.2);
    position: relative;
    min-height: 300px;
    margin: 30px auto;
    max-width: 800px;
}

.love-letter::before {
    content: "💌";
    position: absolute;
    top: -25px;
    left: 50%;
    transform: translateX(-50%);
    font-size: 3em;
    background: white;
    border-radius: 50%;
    padding: 10px;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

/* Styl dla serduszek w zagadce */
.heart-grid {
    display: flex;
    justify-content: center;
    gap: 20px;
    margin: 30px 0;
}

.heart-button {
    font-size: 4em !important;
    padding: 20px !important;
    background: none !important;
    border: none !important;
    border-radius: 50% !important;
    width: 100px !important;
    height: 100px !important;
    transition: all 0.3s !important;
    animation: pulse 2s infinite;
    cursor: pointer !important;
}

.heart-button:hover {
    transform: scale(1.3) rotate(15deg) !important;
    filter: drop-shadow(0 0 10px rgba(255, 77, 109, 0.5));
}

/* Styl dla wiadomości miłosnych */
.messages-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 30px auto;
    max-width: 1000px;
}

.message-card {
    background: white;
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 8px 25px rgba(255, 77, 109, 0.15);
    transition: all 0.3s;
    text-align: center;
    min-height: 150px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    border: 2px solid transparent;
}

.message-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 15px 35px rgba(255, 77, 109, 0.25);
    border-color: #ff4d6d;
}

.message-icon {
    font-size: 3em;
    margin-bottom: 15px;
}

.message-text {
    font-family: 'Montserrat', sans-serif;
    font-size: 1.1em;
    color: #333;
}

/* Animowane bąbelki */
.bubble {
    position: fixed;
    bottom: -100px;
    width: 40px;
    height: 40px;
    background: rgba(255, 77, 109, 0.15);
    border-radius: 50%;
    animation: float linear infinite;
    pointer-events: none;
    z-index: 9999;
    backdrop-filter: blur(2px);
}

/* Sekcja personalizacji */
.personalization {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 20px;
    padding: 25px;
    margin: 30px auto;
    max-width: 600px;
    text-align: center;
    box-shadow: 0 10px 30px rgba(255, 77, 109, 0.2);
}

/* Progress bar */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #ff4d6d, #ff758c) !important;
    border-radius: 10px !important;
}

/* Ukryj sidebar */
[data-testid="stSidebar"] {
    display: none !important;
}

/* Główny kontener */
.stApp {
    margin: 0 auto;
    padding: 20px;
}

.love-timer {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    text-align: center;
    padding: 25px;
    background: linear-gradient(135deg, #fce4ec 0%, #f3e5f5 100%);
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    margin: 20px 0;
    border: 2px solid #e91e63;
}

.timer-title {
    color: #d81b60;
    font-size: 28px;
    font-weight: 700;
    margin-bottom: 25px;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.1);
    padding-bottom: 10px;
    border-bottom: 2px dashed #e91e63;
}

.time-container {
    display: flex;
    flex-direction: column;
    gap: 25px;
}

.time-row {
    display: flex;
    justify-content: center;
    gap: 30px;
    flex-wrap: wrap;
}

.time-box {
    background: white;
    padding: 20px 25px;
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.08);
    min-width: 130px;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    border: 1px solid #f8bbd9;
}

.time-box:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
}

.time-value {
    font-size: 42px;
    font-weight: 800;
    color: #c2185b;
    line-height: 1;
    margin-bottom: 5px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.05);
}

.time-label {
    font-size: 16px;
    color: #880e4f;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

@media (max-width: 768px) {
    .time-row {
        gap: 15px;
    }
    
    .time-box {
        min-width: 110px;
        padding: 15px 20px;
    }
    
    .time-value {
        font-size: 36px;
    }
    
    .timer-title {
        font-size: 24px;
    }
}
</style>
""", unsafe_allow_html=True)

# Funkcja do tworzenia animowanych bąbelków
def create_bubbles(num_bubbles=15):
    bubbles_html = ""
    for i in range(num_bubbles):
        size = random.randint(30, 70)
        left = random.randint(0, 95)
        duration = random.randint(15, 30)
        delay = random.randint(0, 15)
        opacity = random.uniform(0.1, 0.25)
        
        bubbles_html += f"""
        <div class="bubble" style="
            left: {left}vw;
            width: {size}px;
            height: {size}px;
            animation-duration: {duration}s;
            animation-delay: {delay}s;
            background: rgba(255, 77, 109, {opacity});
            border: 2px solid rgba(255, 77, 109, {opacity*0.5});
        "></div>
        """
    return bubbles_html

# Główny kontener
main_container = st.container()

with main_container:
    # Nagłówek z pytaniem
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <h1>💖💕💞 {st.session_state.name}, czy zostaniesz moją walentynką? 💞💕💖</h1>
        """, unsafe_allow_html=True)
    
    love_meter = 100
    love_time = calculate_love_time()
    
    st.markdown("""
    <div class="time-container">
        <div class="timer-title">💖 Nasz Czas Razem 💖</div>
        <div class="time-row">
            <div class="time-box">
                <div class="time-value">{lata}</div>
                <div class="time-label">lata</div>
            </div>
            <div class="time-box">
                <div class="time-value">{miesiące}</div>
                <div class="time-label">miesiące</div>
            </div>
            <div class="time-box">
                <div class="time-value">{dni}</div>
                <div class="time-label">dni</div>
            </div>
        </div>
        <div style="height: 20px;"></div>
        <div class="time-row">
            <div class="time-box">
                <div class="time-value">{wszystkie_dni}</div>
                <div class="time-label">dni</div>
            </div>
            <div class="time-box">
                <div class="time-value">{godziny}</div>
                <div class="time-label">godziny</div>
            </div>
        </div>
        <div style="height: 20px;"></div>
        <div class="time-row">
            <div class="time-box">
                <div class="time-value">{minuty}</div>
                <div class="time-label">minuty</div>
            </div>
            <div class="time-box">
                <div class="time-value">{sekundy}</div>
                <div class="time-label">sekundy</div>
            </div>
        </div>
    </div>
    """.format(
        lata=love_time['lata'],
        miesiące=love_time['miesiące'],
        dni=love_time['dni'],
        wszystkie_dni=love_time['wszystkie_dni'],
        godziny=love_time['godziny'],
        minuty=love_time['minuty'],
        sekundy=love_time['sekundy']
    ), unsafe_allow_html=True)
    
    # Statystyki miłości
    st.markdown("## 📊 Statystyki Miłości")
    col0, col1, col2, col3, col4, col5, col6 = st.columns([9, 4, 4, 4, 4, 4, 8])
    with col1:
        st.metric("💖 Miłość", "∞")
    with col2:
        st.metric("💝 Zaangażowanie", f"100%")
    with col3:
        st.metric("🤗 Wsparcie", "100%")
    with col4:
        st.metric("🌹 Romantyzm", "99%")
    with col5:
        st.metric("🤪 Zwariowanie", "100%")
    
    # List miłosny
    st.markdown("## 💌 List do Ciebie")
    
    love_letter = f"""
    <div style='text-align: center; margin-bottom: 20px;'>
        <span style='font-size: 2em;'>✉️</span><br>
        <span style='font-size: 1.2em; color: #ff4d6d;'>Do mojej ukochanej Weronisi</span>
    </div>
    
    Droga Weronisio,<br><br>
    
    Z każdym dniem coraz mocniej uświadamiam sobie, jak bardzo jesteśmy stworzeni dla siebie. To niesamowite, jak wszystko przy Tobie wydaje się prostsze i takie mega najss. Uwielbiam to, jacy jesteśmy razem – trochę zwariowani, no może bardzo zwariowani, rozumiejący się bez słów i pasujący do siebie niczym Phelps do basenu.<br><br>
    
    Kiedy myślę o nas, mam wrażenie, że naprawdę nie da się być bardziej szczęśliwym. To szczęście nie jest głośne ani przesadzone – jest prawdziwe, ciepłe i daje poczucie, że jestem dokładnie tam, gdzie powinienem być. Przy Tobie czuję się sobą, wszystko jest zawsze super, świetnie i jestem tego największym megafankiem.<br><br>
    
    Dziękuję Ci za każdy wspólny moment, za cierpliwość, czułość i za to, że jesteś. Za to, że każdego dnia sprawiasz, że moje życie jest najlepsze. Chcę spędzić z Tobą nie tylko te Walentynki, ale każde następne dni, miesiące i lata, tworząc razem naszą piękną historię.<br><br>
    
    Zawsze Twój<br>
    <span style='font-size: 1.3em; color: #ff4d6d;'>Mati💖</span>
    """
    
    st.markdown(f"""
    <div class="love-letter">
        {love_letter}
    </div>
    """, unsafe_allow_html=True)
    
    # Zagadka z serduszkami
    st.markdown("## 🧩 Zagadka Miłosna Do Szybkiego Rozgryzańska")
    st.markdown("Klikaj serduszka, aby znaleźć właściwą kombinację")
    
    # Kontener na serduszka
    st.markdown('<div class="heart-grid">', unsafe_allow_html=True)
    
    cols = st.columns(4)
    heart_clicked = False
    
    for i in range(4):
        with cols[i]:
            heart_state = st.session_state.hearts[i]
            heart_emojis = ["❤️", "🩷", "💚", "💙", "💜"]
            heart_emoji = heart_emojis[heart_state % len(heart_emojis)]
            
            if st.button(
                heart_emoji,
                key=f"heart_{i}",
                use_container_width=True
            ):
                st.session_state.hearts[i] = (heart_state + 1) % 5
                heart_clicked = True
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Sprawdzenie rozwiązania po kliknięciu
    if heart_clicked:
        correct_sequence = ["💜", "💙", "🩷", "💚"]
        current_sequence = [
            ["❤️", "🩷", "💚", "💙", "💜"][st.session_state.hearts[j] % 5]
            for j in range(4)
        ]
        
        if current_sequence == correct_sequence:
            st.session_state.puzzle_solved = True
            st.session_state.show_flowers = True
            st.success("🎉 Brawo! Odgadłaś tajny kod miłości! 💖")
            st.balloons()
    
    # Wiadomości miłosne (tylko po rozwiązaniu zagadki)
    if st.session_state.puzzle_solved:
        st.markdown("## 🎁 Wiadomości Miłosne")
        st.success("💖 Udało Ci się! Odblokowałaś wszystkie wiadomości!")
        
        # Wiadomości miłosne
        love_messages = [
            {"icon": "💤", "text": "Kocham Cię bardziej niż spanie"},
            {"icon": "🪶", "text": "Jesteś jak piórko — prawie Cię nie ma, ale zostawiasz po sobie ogromne emocje"},
            {"icon": "✨", "text": "Twoja obecność czyni mój świat magicznym"},
            {"icon": "🤗", "text": "Twój uśmiech jest moim ulubionym widokiem"},
            {"icon": "💕", "text": "Każda chwila z Tobą jest wyjątkowa"},
            {"icon": "🌟", "text": "Świecisz jaśniej niż wszystkie gwiazdy"},
            {"icon": "⚡", "text": "Z Tobą wszystko dzieje się szybciej ekspresie — śmiech, szczęście i bicie mojego serca"},
            {"icon": "📖", "text": "Nasza historia to moja ulubiona książka"},
            {"icon": "🌟", "text": "Motywujesz mnie bardziej niż najlepszy trener i najgłośniejszy doping"},
            {"icon": "☕", "text": "Jesteś jak ciepłe kakao po całym dniu na stoku — po prostu idealna"},
            {"icon": "🏆", "text": "Zdobycie Twojego serca to moje największe zwycięstwo"}
        ]
        
        # Wyświetlanie wiadomości w siatce
        st.markdown('<div class="messages-grid">', unsafe_allow_html=True)
        
        for idx, message in enumerate(love_messages):
            st.markdown(f"""
            <div class="message-card">
                <div class="message-icon">{message['icon']}</div>
                <div class="message-text">{message['text']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Przycisk sekretnej wiadomości
        if st.button("💌 Otwórz sekretną wiadomość", use_container_width=True, type="primary"):
            st.markdown("""
            <div style='
                background: linear-gradient(135deg, #ff4d6d, #ff758c);
                color: white;
                padding: 30px;
                border-radius: 20px;
                margin: 20px 0;
                text-align: center;
                font-family: "Dancing Script", cursive;
                font-size: 2em;
                box-shadow: 0 10px 30px rgba(255, 77, 109, 0.3);
            '>
                Kocham Cię ponad wszystko na świecie!<br>
                Mój wspaniały <b>gryzoniu</b>!
            </div>
            """, unsafe_allow_html=True)

# Efekty specjalne - animowane bąbelki
if st.session_state.show_flowers:
    st.markdown(create_bubbles(20), unsafe_allow_html=True)
    
# Auto-odświeżanie licznika co sekundę
time.sleep(1)
st.rerun()

# Stopka
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #666; font-family: Montserrat;'>Stworzone z ❤️ specjalnie dla Ciebie | Od 24 maja 2021 19:00</p>",
    unsafe_allow_html=True
)