import streamlit as st
import datetime
from gtts import gTTS
from io import BytesIO

st.title("LibraBot")

try:
    st.image("IMG-20261219-WA8207.jpg", width=200)
except:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712107.png", width=200)

st.write("Hi friend! I am LibraBot, your helper for everyone.")

if "history" not in st.session_state:
    st.session_state.history = []

def speak(text):
    try:
        tts = gTTS(text=text, lang="en")
        buf = BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        st.audio(buf, format="audio/mp3")
    except:
        st.write("Voice not available right now")

quotes = [
    "Today is your day. Start small, finish strong!",
    "You are stronger than you think. Keep going!",
    "Small steps every day = Big result!",
    "Do not give up. Your breakthrough is near!",
    "Smile. Someone is happy because of you"
]
day = datetime.date.today().day
today_quote = quotes[day % len(quotes)]
st.success("Daily Quote: " + today_quote)
if st.button("Hear Daily Quote"):
    speak(today_quote)

mode = st.selectbox("Choose your mode:", ["Friend", "Business", "School"])
name = st.text_input("Your name?")

friend = {
    "hi": "Hi! What made you smile today?",
    "hello": "Hello friend! How are you feeling today?",
    "sad": "I am here. Breathe with me. You are not alone.",
    "joke": "Why did Python not go to parties? Too many indentations",
    "prayer": "Prayer is talking to God. He always listens",
    "happy": "Yes! Your smile is medicine. Share it!",
    "tired": "Rest! Even phone needs charging. Drink water",
    "motivation": "Start small. 1 percent better daily is great!",
    "love": "Love is patience plus kindness. Give it freely!",
    "food": "Food tip: Eat well, drink water.",
    "friend": "A true friend is a gift.",
    "bye": "Bye! Come back when you need me"
}

business = {
    "hi": "Hi! Welcome to Business Mode.",
    "money": "Money tip: Save 10 percent of any money you get.",
    "business idea": "Business idea: Sell what people need daily.",
    "customer": "Customer tip: Reply fast, be polite, say thank you.",
    "price": "Price tip: Do not price too low.",
    "sell": "To sell more: Show the benefit, not just the product.",
    "motivation": "Business is hard, but consistency wins.",
    "advert": "Advert tip: Post 1 photo daily on WhatsApp status.",
    "profit": "Profit is Money in minus Money out.",
    "crypto": "Crypto tip: Never invest money you cannot afford to lose.",
    "bye": "Bye! Go and make that money."
}

school = {
    "hi": "Hi! Welcome to School Mode.",
    "exam": "Exam tip: Sleep is better than cramming.",
    "homework": "Do the hardest subject first.",
    "study": "Study tip: 25 minutes focus plus 5 minutes break.",
    "school": "School tip: Ask questions in class.",
    "focus": "Focus tip: Phone away, 1 book, 25 minutes.",
    "math": "Math tip: Practice 1 problem daily.",
    "english": "English tip: Read 1 page daily.",
    "teacher": "Teacher tip: Respect your teacher.",
    "motivation": "You can do it! Small steps every day.",
    "bye": "Bye! Go and shine in school"
}

if mode == "Friend":
    brain = friend
    quick = ["hi", "joke", "sad", "prayer", "motivation", "food"]
elif mode == "Business":
    brain = business
    quick = ["money", "business idea", "customer", "price", "advert", "sell"]
else:
    brain = school
    quick = ["exam", "homework", "study", "focus", "math", "motivation"]

st.write("Tap one below")
cols = st.columns(3)
for i, q in enumerate(quick):
    if cols[i % 3].button(q.title(), key=q + mode):
        show_name = " " + name if name else ""
        reply = "Hi" + show_name + "! " + brain[q]
        st.session_state.history.append((q, reply))
        speak(reply)

st.write("---")
user = st.text_input("Or type here:")

if st.button("Send"):
    msg = user.lower().strip()
    show_name = " " + name if name else ""
    found = False
    for word in brain:
        if word in msg:
            reply = "Hi" + show_name + "! " + brain[word]
            st.session_state.history.append((user, reply))
            found = True
            break
    if not found:
        reply = "I do not know " + user + " yet. Try a button above!"
        st.session_state.history.append((user, reply))

st.write("---")
st.write("Your Chat:")
for you_msg, bot_reply in st.session_state.history:
    st.write("You: " + you_msg)
    st.write("LibraBot: " + bot_reply)
    st.write("")

if st.button("Clear Chat"):
    st.session_state.history = []
    st.rerun()
