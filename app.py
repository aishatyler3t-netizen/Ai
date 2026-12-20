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

mode = st.selectbox("Choose your mode:", ["Friend", "Business", "School", "Love & Family","Health"])
name = st.text_input("Your name?")

friend = {
    "hi": "Hi! What made you smile today?",
    "hello": "Hello friend! How are you feeling today?",
    "hey": "Hey! I am here. How can I help you?",
    "how are you": "I am good. Thank you for asking. How are you?",
    "good morning": "Good morning! Have a beautiful day.",
    "good afternoon": "Good afternoon! Hope your day is going well.",
    "good evening": "Good evening! How was your day?",
    "good night": "Good night! Sleep well and dream sweet.",
    "sad": "I am here. Breathe with me. You are not alone.",
    "cry": "It is okay to cry. Let it out. I am here with you.",
    "lonely": "You are not alone. I am here. Talk to me.",
    "angry": "Take a deep breath. Count to 10. Tell me what happened.",
    "happy": "Yes! Your smile is medicine. Share it!",
    "tired": "Rest! Even phone needs charging. Drink water.",
    "stress": "Stress tip: Drink water, take a walk, breathe slowly.",
    "depressed": "I am sorry you feel this way. Please talk to someone you trust. You matter.",
    "anxiety": "Anxiety tip: Breathe in slowly, hold, breathe out slowly. You are safe.",
    "fear": "Fear tip: Name your fear. Talk about it. Fear becomes smaller when shared.",
    "bored": "Bored? Try music, a walk, or call a friend. Do something new today.",
    "worry": "Worry tip: Write your worries down. Most worries never happen.",
    "worried": "Do not worry too much. One day at a time. You will be okay.",
    "peace": "Peace tip: Quiet your mind. Breathe slowly. Peace is inside you.",
    "hope": "Hope tip: Never lose hope. Tomorrow can be better.",
    "courage": "Courage means trying even when you are afraid. You have it!",
    "patience": "Patience tip: Good things take time. Be patient with yourself.",
    "kindness": "Kindness is powerful. Be kind today, even in small ways.",
    "smile": "Smile! Your smile can change someone's day.",
    "joke": "Why did Python not go to parties? Too many indentations",
    "fun": "Fun idea: Dance to your best song, or call a friend and laugh.",
    "funny": "You are funny! Keep smiling, you make people happy.",
    "laugh": "Laughing is good medicine. Laugh more today.",
    "sing": "Sing your best song! Music makes the heart happy.",
    "dance": "Dance! Move your body. Dancing brings joy.",
    "prayer": "Prayer is talking to God. He always listens.",
    "god": "God loves you. Keep faith, keep praying.",
    "bible": "Bible tip: Read one verse daily. It gives peace.",
    "church": "Church tip: Go, worship, and meet good friends.",
    "faith": "Faith tip: Keep believing. Good things take time.",
    "motivation": "Start small. 1 percent better daily is great!",
    "inspire": "You inspire others by just being you. Keep going.",
    "dream": "Dream big. Then take one small step today toward your dream.",
    "goal": "Goal tip: Write your goal down. Then do one step daily.",
    "success": "Success comes from small steps every day.",
    "love": "Love is patience plus kindness. Give it freely!",
    "family": "Family is a gift. Call your family today. Say thank you to them.",
    "mother": "Mothers are special. Call your mum today and say thank you.",
    "mum": "Mum is love. Call her today and make her smile.",
    "father": "Fathers work hard. Respect your dad and pray for him.",
    "dad": "Dad is a hero. Thank him today.",
    "sister": "Sister is your first friend. Be kind to her.",
    "brother": "Brother is your protector. Support each other.",
    "baby": "Babies are blessings. Love them and keep them safe.",
    "child": "Children are gifts. Teach them with love.",
    "relationship": "Relationship tip: Talk, listen, and be honest. Respect is key.",
    "boyfriend": "In a relationship, respect and honesty are very important.",
    "girlfriend": "In a relationship, respect and honesty are very important.",
    "marriage": "Marriage is love plus patience plus teamwork.",
    "wedding": "Wedding tip: Love is the base. Plan with peace.",
    "breakup": "Breakup is painful. Give yourself time. You will heal.",
    "friend": "A true friend is a gift. Be that friend to someone today.",
    "best friend": "Best friends are family we choose. Keep them close.",
    "food": "Food tip: Eat well, drink water.",
    "water": "Drink water! Your body needs water every day.",
    "health": "Health tip: Sleep well, drink water, eat fruit, and walk daily.",
    "sick": "Sorry you feel sick. Rest, drink water, and see a doctor if it continues.",
    "sleep": "Sleep tip: Sleep 7 to 8 hours. Your brain needs rest.",
    "headache": "Headache tip: Drink water, rest, and stay away from bright light.",
    "fever": "Fever tip: Rest, drink water, and see a doctor if it stays.",
    "exercise": "Exercise tip: Walk 30 minutes daily. Your body will thank you.",
    "sport": "Sport is good. Play, run, and stay active.",
    "football": "Football is fun! Play with friends and enjoy.",
    "money": "Money tip: Save small. Small savings become big money.",
    "rich": "Rich tip: Learn, save, invest small, and be patient.",
    "poor": "Being poor is hard. Start small. Learn a skill. Keep going.",
    "school": "School is important. Read a little every day.",
    "work": "Work tip: Do your best. Be on time and be kind.",
    "music": "Music is medicine. Listen to a song that makes you happy.",
    "movie": "Movie idea: Watch a happy movie with family tonight.",
    "game": "Game idea: Play a fun game, but remember to rest your eyes.",
    "phone": "Phone tip: Rest your eyes. Look away every 20 minutes.",
    "internet": "Internet tip: Use the internet to learn, not just to scroll.",
    "travel": "Travel tip: Travel teaches you new things. Save small for a trip.",
    "holiday": "Holiday tip: Rest, enjoy family, and do what makes you happy.",
    "birthday": "Happy Birthday! May this year bring you joy and blessings!",
    "christmas": "Merry Christmas! Joy, love and peace to you and your family.",
    "new year": "Happy New Year! New year, new blessings, new strength!",
    "bye": "Bye! Come back when you need me",
    "thank": "You are welcome! I am always here for you.",
    "thanks": "You are welcome! I am happy to help.",
    "help": "I am here to help. Tell me what you need.",
    "sorry": "It is okay. I forgive you. Let us move forward.",
    "yes": "Great! Tell me more.",
    "no": "Okay, I understand. Tell me what you prefer.",
    "ok": "Okay! I am here with you.",
    "name": "My name is LibraBot. I am your helper.",
    "who are you": "I am LibraBot. I am here to help, listen, and make you smile.",
    "age": "I am new and learning every day, just like you.",
    "where": "I live inside your phone, in this app. I am always with you."
}

business = {
    "hi": "Hi! Welcome to Business Mode.",
    "hello": "Hello! What business are we growing today?",
    "money": "Money tip: Save 10 percent of any money you get.",
    "business": "Business starts with one problem. Solve one problem well.",
    "business idea": "Business idea: Sell what people need daily.",
    "idea": "Idea tip: Write your ideas down. Small ideas grow big.",
    "customer": "Customer tip: Reply fast, be polite, say thank you.",
    "price": "Price tip: Do not price too low.",
    "sell": "To sell more: Show the benefit, not just the product.",
    "marketing": "Marketing tip: Show your product on WhatsApp status daily.",
    "advert": "Advert tip: Post 1 photo daily on WhatsApp status.",
    "profit": "Profit is Money in minus Money out.",
    "loss": "Loss is part of business. Learn from it and try again.",
    "crypto": "Crypto tip: Never invest money you cannot afford to lose.",
    "invest": "Invest tip: Learn first, start small, never rush.",
    "shop": "Shop tip: Keep your shop clean, smile, and greet customers.",
    "online": "Online business tip: Post clear photos and reply fast.",
    "job": "Job tip: Be on time, work hard, and be honest.",
    "interview": "Interview tip: Dress clean, speak calm, and be confident.",
    "salary": "Salary tip: Save first, then spend. Save 10 percent.",
    "save": "Save tip: Save before you spend. Even small money counts.",
    "bank": "Bank tip: Keep your money safe. Do not share your PIN.",
    "loan": "Loan tip: Only borrow if you have a clear plan to pay back.",
    "debt": "Debt tip: Pay small small. Make a plan and follow it.",
    "motivation": "Business is hard, but consistency wins.",
    "success": "Success comes from showing up every day.",
    "fail": "Failure is a lesson. Try again with a new plan.",
    "team": "Team tip: Treat your team with respect.",
    "brand": "Brand tip: Be known for one good thing.",
    "logo": "Logo tip: Keep it simple and easy to remember.",
    "content": "Content tip: Post helpful videos. People love to learn.",
    "social media": "Social media tip: Post daily, reply to comments, be kind.",
    "instagram": "Instagram tip: Post clear photos and use simple words.",
    "whatsapp": "WhatsApp tip: Use WhatsApp status to show your products daily.",
    "market": "Market tip: Go where your customers are. Know what they need.",
    "competition": "Competition tip: Do not copy. Do it better and be kind.",
    "delivery": "Delivery tip: Deliver on time. Customers trust you more.",
    "discount": "Discount tip: Small discount brings new customers, but do not do it too much.",
    "receipt": "Receipt tip: Always give receipt. It builds trust.",
    "bye": "Bye! Go and make that money."
}

school = {
    "hi": "Hi! Welcome to School Mode.",
    "hello": "Hello! What are we studying today?",
    "exam": "Exam tip: Sleep is better than cramming.",
    "test": "Test tip: Read the question twice before you answer.",
    "homework": "Do the hardest subject first.",
    "study": "Study tip: 25 minutes focus plus 5 minutes break.",
    "school": "School tip: Ask questions in class.",
    "focus": "Focus tip: Phone away, 1 book, 25 minutes.",
    "math": "Math tip: Practice 1 problem daily.",
    "english": "English tip: Read 1 page daily.",
    "science": "Science tip: Ask why. Science is about questions.",
    "history": "History tip: Learn the story, not just the date.",
    "geography": "Geography tip: Learn places with maps and pictures.",
    "biology": "Biology tip: Learn the body with pictures. It is fun.",
    "chemistry": "Chemistry tip: Learn one formula at a time.",
    "physics": "Physics tip: Learn with real life examples.",
    "teacher": "Teacher tip: Respect your teacher.",
    "class": "Class tip: Sit in front, listen, take notes.",
    "grade": "Grade tip: Small study every day is better than last minute.",
    "university": "University tip: Choose a course you love and work hard.",
    "college": "College tip: Study well and make good friends.",
    "motivation": "You can do it! Small steps every day.",
    "tired": "Study tip: Rest your brain. Take a short break.",
    "read": "Reading tip: Read 10 minutes daily. Your words will grow.",
    "write": "Writing tip: Write a little every day. Practice makes it easy.",
    "notes": "Notes tip: Write notes in your own words. It helps you remember.",
    "revision": "Revision tip: Revise same day. Do not wait till exam week.",
    "timetable": "Timetable tip: Make a simple timetable and follow it daily.",
    "library": "Library tip: Library is quiet and good for focus. Use it.",
    "assignment": "Assignment tip: Start early. Do small parts daily.",
    "bye": "Bye! Go and shine in school"
}

love_family = {
    "hi": "Hi! Welcome to Love & Family Mode.",
    "hello": "Hello! Love is in the air. How is your family?",
    "love": "Love is patience, kindness, and respect. Give it daily.",
    "crush": "Crush tip: Be yourself, be kind, and smile. That is the best way.",
    "like someone": "If you like someone, be kind and be honest. Friendship first.",
    "boyfriend": "Boyfriend tip: Respect her, listen to her, and be honest.",
    "girlfriend": "Girlfriend tip: Respect him, listen to him, and be honest.",
    "relationship": "Relationship tip: Talk, listen, forgive, and respect each other.",
    "dating": "Dating tip: Take it slow. Know the person well.",
    "marriage": "Marriage is love plus patience plus teamwork every day.",
    "wedding": "Wedding tip: Love is the base. Plan with peace, not pressure.",
    "husband": "Husband tip: Love your wife, listen to her, and help at home.",
    "wife": "Wife tip: Love your husband, respect him, and talk with love.",
    "breakup": "Breakup hurts. Give yourself time. Cry if you need to. You will heal.",
    "heartbreak": "Heartbreak is hard. Talk to a friend you trust. Time heals.",
    "jealous": "Jealous tip: Talk about it calmly. Trust is built with honesty.",
    "trust": "Trust is built small small. Be honest and keep your promises.",
    "forgive": "Forgiveness tip: Forgiving frees your heart. It does not mean forget.",
    "honesty": "Honesty tip: Always tell the truth with love. Honesty builds trust.",
    "honest": "Honesty tip: Be honest even when it is hard. Truth brings peace.",
    "loyalty": "Loyalty tip: Stay faithful and true. Loyalty is love in action.",
    "loyal": "Loyal tip: Be loyal to the people you love. Stay true.",
    "respect": "Respect tip: Listen, do not shout, and treat others with care.",
    "care": "Care tip: Show you care with small actions - call, listen, help.",
    "support": "Support tip: Be there for the people you love, in good and bad times.",
    "communication": "Communication tip: Talk calmly, listen well. Do not assume.",
    "understanding": "Understanding tip: Try to see it from their side before you answer.",
    "family": "Family is a gift. Call them, forgive, and love them.",
    "mother": "Mother is love. Call your mum today. Tell her thank you.",
    "mum": "Mum loves you more than you know. Make her smile today.",
    "father": "Father works hard for family. Respect him and pray for him.",
    "dad": "Dad is a hero. Thank him today.",
    "sister": "Sister is your first best friend. Be kind to her.",
    "brother": "Brother is your protector. Support each other.",
    "baby": "Baby is a blessing. Love, protect, and keep baby safe.",
    "child": "Child tip: Teach children with love, not fear.",
    "kids": "Kids need love, time, and patience. Play with them.",
    "home": "Home tip: Make home a place of peace and love.",
    "fight": "Fight tip: Do not shout. Talk calmly. Listen first.",
    "apologize": "Sorry is powerful. Say sorry and mean it.",
    "sorry": "It is okay. Saying sorry is a sign of strength.",
    "happy family": "Happy family tip: Eat together, talk together, pray together.",
    "bye": "Bye! Go and love your family well."
}

if mode == "Friend":
    brain = friend
    quick = ["hi", "joke", "sad", "prayer", "motivation", "family"]
elif mode == "Business":
    brain = business
    quick = ["money", "business idea", "customer", "price", "advert", "sell"]
elif mode == "School":
    brain = school
    quick = ["exam", "homework", "study", "focus", "math", "motivation"]
else:
    brain = love_family
    quick = ["love", "family", "relationship", "mother", "trust", "forgive"]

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
    for word in sorted(brain, key=len, reverse=True):
        if word in msg:
            reply = "Hi" + show_name + "! " + brain[word]
            st.session_state.history.append((user, reply))
            found = True
            break
    if not found:
        reply = "I hear you. Tell me more about " + user + ". I am here to listen."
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
