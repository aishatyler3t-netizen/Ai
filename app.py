import streamlit as st
import datetime
from gtts import gTTS
from io import BytesIO

st.title("LibraBot ♎")

# PICTURE
try:
    st.image("IMG-20261219-WA8207.jpg", width=200)
except:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712107.png", width=200)

st.write("Hi friend! I'm LibraBot, your helper for everyone.")

def speak(text):
    try:
        tts = gTTS(text=text, lang='en')
        buf = BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        st.audio(buf, format='audio/mp3')
    except:
        st.write("Voice not available right now")

# Daily Quote
quotes = [
    "Today is your day. Start small, finish strong!",
    "You are stronger than you think. Keep going!",
    "Small steps every day = Big result!",
    "Don't give up. Your breakthrough is near!",
    "Smile. Someone is happy because of you"
]
day = datetime.date.today().day
today_quote = quotes[day % len(quotes)]
st.success(f"🌟 Daily Quote: {today_quote}")
if st.button("🔊 Hear Daily Quote"):
    speak(today_quote)

mode = st.selectbox("Choose your mode:", ["💛 Friend", "💼 Business", "📚 School"])
name = st.text_input("Your name?")

friend = {
    "hi": "Hi! What made you smile today?",
    "hello": "Hello friend! How are you feeling today?",
    "sad": "Aww I'm here. Breathe with me: in... out... You're not alone.",
    "joke": "Why did Python not go to parties? Too many indentations",
    "prayer": "Prayer is talking to God. He always listens",
    "happy": "Yesss! Your smile is medicine. Share it!",
    "tired": "Rest! Even phone needs charging. Drink water",
    "motivation": "Start small. 1 percent better daily = 37 times better in 1 year!",
    "love": "Love = patience + kindness. Give it freely!",
    "food": "Food tip: Eat well, drink water, your body is your engine!",
    "friend": "A true friend is a gift. Be that friend to someone today!",
    "bye": "Bye! Come back when you need me"
}

business = {
    "hi": "Hi! Welcome to Business Mode. What business are we growing today?",
    "money": "Money tip: Save 10 percent of any money you get. Track every naira.",
    "business idea": "Business idea: Sell what people need daily - food, data, clothes, services. Start small, solve 1 problem.",
    "customer": "Customer tip: Reply fast, be polite, and always say thank you. Happy customer brings 2 more.",
    "price": "Price tip: Don't price too low. Price for your time + cost + small profit.",
    "sell": "To sell more: Show the benefit, not just the product. People buy results.",
    "motivation": "Business is hard, but consistency wins. Show up every day.",
    "advert": "Advert tip: Post 1 video or photo daily, use WhatsApp status. People buy what they see.",
    "profit": "Profit = Money in - Money out. Write it down every week.",
    "crypto": "Crypto tip: Never invest money you cannot afford to lose. Learn first!",
    "bye": "Bye! Go and make that money. Come back for more ideas"
}

school = {
    "hi": "Hi! Welcome to School Mode. What are we studying today?",
    "exam": "Exam tip: Sleep is better than cramming. Your brain remembers when rested!",
    "homework": "Do the hardest subject first when your energy is high!",
    "study": "Study tip: 25 minutes focus + 5 minutes break = smart brain!",
    "school": "School tip: Ask questions in class. No question is stupid.",
    "focus": "Focus tip: Phone away, 1 book, 25 minutes. You can do it!",
    "math": "Math tip: Practice 1 problem daily. Math is a muscle.",
    "english": "English tip: Read 1 page daily. Your words will grow.",
    "teacher": "Teacher tip: Respect your teacher, they are your shortcut to success!",
    "motivation": "You can do it! Small steps every day = big result.",
    "bye": "Bye! Go and shine in school"
}

if mode == "💛 Friend":
    brain = friend
    quick = ["hi", "joke", "sad", "prayer", "motivation", "food"]
elif mode == "💼 Business":
    brain = business
    quick = ["money", "business idea", "customer", "price", "advert", "sell"]
else:
    brain = school
    quick = ["exam", "homework", "study", "focus", "math", "motivation"]

st.write("Tap one 👇")
cols = st.columns(3)
for i, q in enumerate(quick):
    if cols[i % 3].button(q.title(), key=q+mode):
        show_name = f" {name}" if name else ""
        reply = f"Hi{show_name}! {brain[q]}"
        st.write(f"You: {q}")
        st.write(f"LibraBot: {reply}")
        speak(reply)

st.write("---")
user = st.text_input("Or type here:")

if st.button("Send"):
    msg = user.lower().strip()
    show_name = f" {name}" if name else ""
    found = False
    for word in brain:
        if word in msg:
            reply = f"Hi{show_name}! {brain[word]}"
            st.write(f"LibraBot: {reply}")
            speak(reply)
            found = True
            break
    if not found:
        st.write(f"LibraBot: I don't know '{user}' yet in {mode} mode. Try tapping a button above!")
