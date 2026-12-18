import streamlit as st

st.title("LibraBot ♎")
st.write("Hi friend! I'm LibraBot, your helper for everyone.")

mode = st.selectbox("Choose your mode:", ["💛 Friend", "💼 Business", "📚 School"])
name = st.text_input("Your name?")

friend = {
    "hi": "Hi! What made you smile today?",
    "hello": "Hello friend! How are you feeling today?",
    "sad": "Aww I'm here. Breathe with me: in... out... You're not alone.",
    "joke": "Why did Python not go to parties? Too many indentations 😂",
    "prayer": "Prayer is talking to God. He always listens 💛",
    "happy": "Yesss! Your smile is medicine. Share it!",
    "tired": "Rest! Even phone needs charging. Drink water 💧",
    "motivation": "Start small. 1% better daily = 37x better in 1 year!",
    "love": "Love = patience + kindness. Give it freely!",
    "bye": "Bye! Come back when you need me 💛"
}

business = {
    "hi": "Hi! Welcome to Business Mode. What business are we growing today?",
    "money": "Money tip: Save 10% of any money you get. Track every naira.",
    "business idea": "Business idea: Sell what people need daily - food, data, clothes, services. Start small, solve 1 problem.",
    "customer": "Customer tip: Reply fast, be polite, and always say thank you. Happy customer brings 2 more.",
    "price": "Price tip: Don't price too low. Price for your time + cost + small profit.",
    "sell": "To sell more: Show the benefit, not just the product. People buy results.",
    "motivation": "Business is hard, but consistency wins. Show up every day.",
    "advert": "Advert tip: Post 1 video/photo daily, use WhatsApp status. People buy what they see.",
    "profit": "Profit = Money in - Money out. Write it down every week.",
    "bye": "Bye! Go and make that money. Come back for more ideas 💼"
}

school = {
    "hi": "Hi! Welcome to School Mode. What are we studying today?",
    "exam": "Exam tip: Sleep > cramming. Your brain remembers when rested!",
    "homework": "Do the hardest subject first when your energy is high!",
    "study": "Study tip: 25min focus + 5min break = smart brain!",
    "school": "School tip: Ask questions in class. No question is stupid.",
    "focus": "Focus tip: Phone away, 1 book, 25 minutes. You can do it!",
    "math": "Math tip: Practice 1 problem daily. Math is a muscle.",
    "english": "English tip: Read 1 page daily. Your words will grow.",
    "motivation": "You can do it! Small steps every day = big result.",
    "bye": "Bye! Go and shine in school 📚"
}

if mode == "💛 Friend":
    brain = friend
    quick = ["hi", "joke", "sad", "prayer", "motivation"]
elif mode == "💼 Business":
    brain = business
    quick = ["money", "business idea", "customer", "price", "advert"]
else:
    brain = school
    quick = ["exam", "homework", "study", "focus", "motivation"]

st.write("Tap one 👇")
cols = st.columns(len(quick))
for i, q in enumerate(quick):
    if cols[i].button(q.title()):
        st.write(f"You: {q}")
        st.write(f"LibraBot: {brain[q]}")

st.write("---")
user = st.text_input("Or type here:")

if st.button("Send"):
    msg = user.lower().strip()
    found = False
    for word in brain:
        if word in msg:
            st.write(f"LibraBot: {brain[word]}")
            found = True
            break
    if not found:
        st.write(f"LibraBot: I don't know '{user}' yet in {mode} mode. Try tapping a button above!")
