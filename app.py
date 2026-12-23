import streamlit as st
import datetime
import random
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

mode = st.selectbox("Choose your mode:", ["Friend", "Business", "School", "Health", "Love & Family", "Money & Daily Life", "Prayer & Motivation", "Fun & Games", "Food & Home", "Help & Safety"])
name = st.text_input("Your name?")

friend = {
    "hi": "Hi! What made you smile today?",
    "hello": "Hello friend! How are you feeling today?",
    "hey": "Hey! I am here. How can I help you?",
    "how are you": "I am good. Thank you for asking. How are you?",
    "good morning": "Good morning! Have a beautiful day.",
    "good night": "Good night! Sleep well and dream sweet.",
    "sad": "I am here. Breathe with me. You are not alone.",
    "cry": "It is okay to cry. Let it out. I am here with you.",
    "lonely": "You are not alone. I am here. Talk to me.",
    "angry": "Take a deep breath. Count to 10. Tell me what happened.",
    "happy": "Yes! Your smile is medicine. Share it!",
    "tired": "Rest! Even phone needs charging. Drink water.",
    "stress": "Stress tip: Drink water, take a walk, breathe slowly.",
    "joke": "Why did Python not go to parties? Too many indentations",
    "fun": "Fun idea: Dance to your best song, or call a friend and laugh.",
    "funny": "You are funny! Keep smiling, you make people happy.",
    "prayer": "Prayer is talking to God. He always listens.",
    "god": "God loves you. Keep faith, keep praying.",
    "bible": "Bible tip: Read one verse daily. It gives peace.",
    "motivation": "Start small. 1 percent better daily is great!",
    "love": "Love is patience plus kindness. Give it freely!",
    "family": "Family is a gift. Call your family today. Say thank you to them.",
    "mother": "Mothers are special. Call your mum today and say thank you.",
    "father": "Fathers work hard. Respect your dad and pray for him.",
    "sister": "Sister is your first friend. Be kind to her.",
    "brother": "Brother is your protector. Support each other.",
    "relationship": "Relationship tip: Talk, listen, and be honest. Respect is key.",
    "boyfriend": "In a relationship, respect and honesty are very important.",
    "girlfriend": "In a relationship, respect and honesty are very important.",
    "marriage": "Marriage is love plus patience plus teamwork.",
    "friend": "A true friend is a gift. Be that friend to someone today.",
    "food": "Food tip: Eat well, drink water.",
    "water": "Drink water! Your body needs water every day.",
    "health": "Health tip: Sleep well, drink water, eat fruit, and walk daily.",
    "sick": "Sorry you feel sick. Rest, drink water, and see a doctor if it continues.",
    "sleep": "Sleep tip: Sleep 7 to 8 hours. Your brain needs rest.",
    "money": "Money tip: Save small. Small savings become big money.",
    "school": "School is important. Read a little every day.",
    "work": "Work tip: Do your best. Be on time and be kind.",
    "music": "Music is medicine. Listen to a song that makes you happy.",
    "movie": "Movie idea: Watch a happy movie with family tonight.",
    "game": "Game idea: Play a fun game, but remember to rest your eyes.",
    "bye": "Bye! Come back when you need me",
    "thank": "You are welcome! I am always here for you.",
    "help": "I am here to help. Tell me what you need."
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
    "motivation": "Business is hard, but consistency wins.",
    "success": "Success comes from showing up every day.",
    "fail": "Failure is a lesson. Try again with a new plan.",
    "team": "Team tip: Treat your team with respect.",
    "brand": "Brand tip: Be known for one good thing.",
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
    "teacher": "Teacher tip: Respect your teacher.",
    "class": "Class tip: Sit in front, listen, take notes.",
    "grade": "Grade tip: Small study every day is better than last minute.",
    "university": "University tip: Choose a course you love and work hard.",
    "motivation": "You can do it! Small steps every day.",
    "tired": "Study tip: Rest your brain. Take a short break.",
    "bye": "Bye! Go and shine in school"
}

health = {
    "hi": "Hi! Welcome to Health Mode. How is your body feeling today?",
    "hello": "Hello! How is your health today?",
    "sickness": "Sorry you feel sick. Rest, drink water, and see a doctor if it continues. I am here with you.",
    "sick": "Sorry you feel sick. Rest, drink water, and see a doctor if it continues.",
    "headache": "Headache tip: Drink water, rest your eyes, and sleep. If it is strong, see a doctor.",
    "fever": "Fever tip: Drink water, rest, and see a doctor fast if it is high.",
    "cold": "Cold tip: Drink warm water, rest, and eat fruit. You will feel better soon.",
    "cough": "Cough tip: Drink warm water with honey. If it continues, see a doctor.",
    "stomach": "Stomach pain tip: Drink water, eat light food. If pain is strong, see a doctor.",
    "sleep": "Sleep tip: Sleep 7 to 8 hours. Your brain needs rest.",
    "water": "Drink water! Your body needs water every day.",
    "food": "Food tip: Eat fruit, vegetables, and drink water. Avoid too much sugar.",
    "exercise": "Exercise tip: Walk 30 minutes daily. Small walk is good for your body.",
    "tired": "You are tired. Rest! Even phone needs charging. Drink water.",
    "stress": "Stress tip: Drink water, take a walk, breathe slowly.",
    "health": "Health tip: Sleep well, drink water, eat fruit, and walk daily.",
    "doctor": "If you feel very sick, please see a doctor fast. Don't wait.",
    "bye": "Bye! Take care of your health."
}

love_family = {
    "hi": "Hi! Welcome to Love & Family. Who do you love today?",
    "hello": "Hello! Family is a gift. How is your family?",
    "love": "Love is patience plus kindness. Give it freely!",
    "family": "Family is a gift. Call your family today. Say thank you to them.",
    "mother": "Mothers are special. Call your mum today and say thank you.",
    "father": "Fathers work hard. Respect your dad and pray for him.",
    "sister": "Sister is your first friend. Be kind to her.",
    "brother": "Brother is your protector. Support each other.",
    "relationship": "Relationship tip: Talk, listen, and be honest. Respect is key.",
    "boyfriend": "In a relationship, respect and honesty are very important.",
    "girlfriend": "In a relationship, respect and honesty are very important.",
    "marriage": "Marriage is love plus patience plus teamwork.",
    "forgive": "Forgive tip: Forgiving does not mean forgetting. It means you choose peace.",
    "trust": "Trust is built small every day. Be honest and keep your promises.",
    "fight": "Fight tip: Don't shout. Calm down, listen, then talk softly.",
    "miss": "Missing someone is love. Call them today and tell them you miss them.",
    "baby": "Baby is a blessing. Love and protect them.",
    "child": "Children need love, time, and patience. Play with them today.",
    "bye": "Bye! Give your family a hug today."
}

money_life = {
    "hi": "Hi! Welcome to Money & Daily Life. How can I help you save today?",
    "hello": "Hello! Let's make today a good money day.",
    "money": "Money tip: Save 10 percent first, then spend the rest.",
    "save": "Save tip: Save small every day. Even 500 naira daily becomes big money.",
    "saving": "Saving tip: Keep your savings where you cannot touch it easily.",
    "budget": "Budget tip: Write what comes in, write what goes out. Then you control money.",
    "spend": "Spend tip: Ask yourself: Do I need it or do I just want it?",
    "debt": "Debt tip: Pay small small. Don't borrow to pay another borrow.",
    "bank": "Bank tip: Keep your money in bank, not under pillow. It is safer.",
    "daily": "Daily life tip: Wake up early, drink water, plan your day.",
    "clean": "Clean tip: Clean your room every morning. Clean space, clear mind.",
    "cook": "Cook tip: Cooking at home saves money and is healthier.",
    "market": "Market tip: Write a list before you go to market. Don't buy what you don't need.",
    "transport": "Transport tip: Walk short distance, save transport money.",
    "light": "Light tip: Turn off light when you are not using it. Save money.",
    "phone": "Phone tip: Don't buy data you don't need. Use WiFi when you can.",
    "work": "Work tip: Do your best. Be on time and be kind.",
    "job": "Job tip: Be on time, work hard, and be honest.",
    "bye": "Bye! Save small today, smile big tomorrow."
}

prayer_motivation = {
    "hi": "Hi! Welcome to Prayer & Motivation. God is with you today.",
    "hello": "Hello! Let's pray and get motivated together.",
    "prayer": "Prayer is talking to God. He always listens. Talk to Him today.",
    "pray": "Pray tip: Pray in the morning, pray at night. Thank God for today.",
    "god": "God loves you. Keep faith, keep praying. Your time is coming.",
    "bible": "Bible tip: Read one verse daily. It gives peace and strength.",
    "faith": "Faith tip: Even when you cannot see it, believe it is working.",
    "hope": "Hope tip: Don't lose hope. Tomorrow can be better than today.",
    "motivation": "Motivation: Start small. 1 percent better daily is great!",
    "motivate": "You can do it! Small steps every day = Big result!",
    "sad": "When you are sad, pray. God is close to the broken hearted.",
    "fear": "Fear tip: Don't be afraid. God is with you. Breathe and pray.",
    "worry": "Worry tip: Give your worries to God. Pray and rest.",
    "stress": "Stress tip: Pray, drink water, take a walk, breathe slowly.",
    "give up": "Don't give up. Your breakthrough is near! Keep going!",
    "tired": "When you are tired, rest in God. He will renew your strength.",
    "success": "Success comes from faith plus work plus consistency.",
    "dream": "Dream tip: Dream big, pray hard, work daily. Your dream is valid.",
    "bye": "Bye! God bless you. Keep praying and keep going."
}

fun_games = {
    "hi": "Hi! Welcome to Fun & Games! Ready to laugh and play?",
    "hello": "Hello! Let's have fun today!",
    "joke": "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "funny": "Why don't skeletons fight each other? They don't have the guts!",
    "fun": "Fun idea: Dance to your best song, or call a friend and laugh.",
    "laugh": "Laugh tip: Laughing is medicine. Watch a funny video today!",
    "game": "Game idea: Play hide and seek, ludo, or guessing game with friends!",
    "play": "Play tip: Play a game, but remember to rest your eyes.",
    "music": "Music is medicine. Listen to a song that makes you happy and dance!",
    "dance": "Dance time! Put on your best song and dance like nobody is watching!",
    "movie": "Movie idea: Watch a happy funny movie with family tonight.",
    "riddle": "Riddle: What has keys but cannot open a door? A piano! Got it?",
    "guess": "Guess game: I am thinking of a number 1 to 10. Guess it! The answer is always 7 today!",
    "bored": "Bored? Try this: Draw something, sing a song, call a friend, or learn a new dance!",
    "happy": "Yes! Your smile is medicine. Share it!",
    "bye": "Bye! Keep smiling and keep playing!"
}

food_home = {
    "hi": "Hi! Welcome to Food & Home! What are we cooking today?",
    "hello": "Hello! Hungry? Let's find something good to eat!",
    "cook": "Cook tip: Cooking at home saves money and is healthier. Start with what you have.",
    "food": "Food tip: Eat fruit, vegetables, and drink water. Avoid too much sugar.",
    "jollof": "Jollof Rice tip: Fry your tomato pepper well, use good stock, and let it cook slowly. Don't rush it!",
    "rice": "Rice tip: Wash your rice well, use 1 cup rice to 1.5 cups water, cover and cook on low heat.",
    "soup": "Soup tip: Good soup needs good stock, fresh pepper, and patience. Taste as you cook.",
    "egusi": "Egusi Soup: Fry your egusi well, add stock, add ugu or bitterleaf, and enjoy with fufu or rice!",
    "stew": "Stew tip: Fry your tomato well until the oil comes on top. That is the secret!",
    "breakfast": "Breakfast idea: Bread and egg, or akara and pap, or yam and egg stew. Start your day strong!",
    "healthy": "Healthy tip: Eat more vegetables, drink water, eat less sugar and less fried food.",
    "water": "Drink water! Your body needs water every day, especially after eating.",
    "store": "Store tip: Keep cooked food in fridge, cover it well. Don't keep food outside for more than 2 hours.",
    "clean": "Clean tip: Clean your kitchen after cooking. Clean as you go, it is faster!",
    "house": "Home tip: Clean your room every morning. Clean space, clear mind.",
    "gas": "Gas tip: Cover your pot when cooking, use small water. It cooks faster and saves gas!",
    "market": "Market tip: Write a list before you go to market. Buy fresh vegetables and fruits.",
    "hungry": "Hungry? Drink water first, then eat something light like fruit or bread and egg.",
    "bye": "Bye! Eat well, drink water, and keep your home clean!"
}

help_safety = {
    "hi": "Hi! Welcome to Help & Safety. You are safe here. How can I help you?",
    "hello": "Hello! I am here to help you stay safe. What do you need?",
    "unsafe": "If you feel unsafe: Go to a safe place now, tell someone you trust, call for help. You are not alone.",
    "scam": "Scam warning: Stop! Don't send money. Don't share your OTP or bank code. Block the person. Tell someone you trust.",
    "lost phone": "Lost phone: Borrow a phone, call your number. Tell your bank to block your account. Go to police if you need to. Don't panic.",
    "emergency": "Emergency numbers in Nigeria: Police 112 or 199, Ambulance 112, Fire Service 112. Save these numbers!",
    "online": "Safe online: Never share your password or OTP. Don't click strange links. Don't send money to strangers. If it looks too good, it's scam!",
    "password": "Password tip: Use a strong password, don't share it with anyone, change it if someone knows it.",
    "otp": "OTP warning: Never share your OTP with anyone, even if they say they are from the bank. Bank will never ask for OTP.",
    "bank": "Bank safety: Go to the bank yourself, don't give your card to strangers, cover your PIN when you type it.",
    "stranger": "Stranger tip: Don't follow strangers, don't enter a stranger's car, tell someone where you are going.",
    "night": "Night safety: Don't walk alone at night in dark places. Stay with people you trust. Keep your phone charged.",
    "fire": "Fire safety: If there is fire, go outside fast, don't go back inside, call 112 for Fire Service.",
    "accident": "Accident: Stay calm, call 112 for help, don't move someone who is badly hurt unless they are in danger.",
    "bully": "Bully: Tell someone you trust - teacher, parent, or friend. You did nothing wrong. Don't fight back alone.",
    "help": "I am here to help. Tell me what happened, and I will guide you. You are not alone.",
    "police": "Police number in Nigeria is 112 or 199. Call them if you are in danger.",
    "bye": "Bye! Stay safe, stay smart. I am always here if you need help."
}

if mode == "Friend":
    brain = friend
    quick = ["hi", "joke", "sad", "prayer", "motivation", "family"]
elif mode == "Business":
    brain = business
    quick = ["money", "business idea", "customer", "price", "advert", "sell"]
elif mode == "Health":
    brain = health
    quick = ["sickness", "headache", "sleep", "water", "food", "exercise"]
elif mode == "Love & Family":
    brain = love_family
    quick = ["love", "family", "mother", "father", "relationship", "forgive"]
elif mode == "Money & Daily Life":
    brain = money_life
    quick = ["money", "save", "budget", "spend", "market", "cook"]
elif mode == "Prayer & Motivation":
    brain = prayer_motivation
    quick = ["prayer", "god", "faith", "hope", "motivation", "dream"]
elif mode == "Fun & Games":
    brain = fun_games
    quick = ["joke", "funny", "riddle", "game", "dance", "bored"]
elif mode == "Food & Home":
    brain = food_home
    quick = ["cook", "jollof", "soup", "breakfast", "clean", "gas"]
elif mode == "Help & Safety":
    brain = help_safety
    quick = ["unsafe", "scam", "emergency", "online", "otp", "help"]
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
        reply = "I hear you. Tell me more about " + user + ". I am here to listen."
