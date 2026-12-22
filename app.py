import streamlit as st

st.set_page_config(page_title="LibraBot", page_icon="🤖")
st.title("🤖 LibraBot")
st.write("Your friend, your helper, your LibraBot! Ask me anything!")

branch = st.sidebar.selectbox("Choose a Branch", [
    "👋 Friend",
    "💼 Business",
    "📚 School",
    "❤️ Health",
    "💕 Love & Family",
    "💰 Money & Daily Life",
    "🙏 Prayer & Motivation",
    "🎮 Fun & Games",
    "🍔 Food & Home",
    "🆘 Help & Safety"
])

# BRANCH 1 - FRIEND
if branch == "👋 Friend":
    st.header("👋 Friend")
    st.write("Hi! I'm here to chat with you!")
    q = st.selectbox("What do you want to talk about?", [
        "I feel lonely",
        "I feel bored",
        "I feel happy",
        "I feel sad",
        "Tell me a joke"
    ])
    if st.button("Ask LibraBot", key="b1"):
        if q == "I feel lonely":
            st.success("You are not alone. I'm here with you. Call someone you love, go outside, smile. You matter! ❤️")
        elif q == "I feel bored":
            st.success("Let's do something fun! Go for a walk, listen to music, learn something new, or play a game in Fun & Games branch! 🎮")
        elif q == "I feel happy":
            st.success("Yay! I love that for you! Enjoy this moment, smile, and share your happiness with someone! 😊")
        elif q == "I feel sad":
            st.success("It's okay to feel sad. Breathe in, breathe out. Talk to someone you trust. Tomorrow will be better. I'm here for you. 🤗")
        elif q == "Tell me a joke":
            st.success("Why did the chicken cross the road? To get to the other side! 😂😂")

# BRANCH 2 - BUSINESS
elif branch == "💼 Business":
    st.header("💼 Business")
    st.write("Let's grow your business!")
    q = st.selectbox("What do you need?", [
        "How do I start a small business?",
        "How do I get customers?",
        "How do I price my product?",
        "How do I advertise for free?",
        "Business name ideas"
    ])
    if st.button("Ask LibraBot", key="b2"):
        if q == "How do I start a small business?":
            st.success("Start small! Find what people need, start with what you have, sell to friends and family first, then grow little by little.")
        elif q == "How do I get customers?":
            st.success("Post on WhatsApp Status every day, tell friends, give good service, ask happy customers to tell others. Good service brings customers!")
        elif q == "How do I price my product?":
            st.success("Add your cost + your time + small profit. Don't sell too cheap, don't sell too expensive. Check what others charge.")
        elif q == "How do I advertise for free?":
            st.success("Use WhatsApp Status, Facebook, Instagram, TikTok. Post your product daily, show videos, use good pictures!")
        elif q == "Business name ideas":
            st.success("Try: Libra Stores, Libra Foods, Libra Fashion, Libra Beauty, Libra Tech. Short, easy to remember!")

# BRANCH 3 - SCHOOL
elif branch == "📚 School":
    st.header("📚 School")
    st.write("Let's learn and pass!")
    q = st.selectbox("What do you need?", [
        "How do I study well?",
        "I don't understand Maths",
        "How do I pass exams?",
        "How do I focus?",
        "How do I write a good essay?"
    ])
    if st.button("Ask LibraBot", key="b3"):
        if q == "How do I study well?":
            st.success("Study small every day, not only before exam. Read, write, repeat. Teach someone what you learned!")
        elif q == "I don't understand Maths":
            st.success("Don't fear Maths! Practice one topic at a time, watch videos, ask your teacher, practice 5 questions daily. You can do it!")
        elif q == "How do I pass exams?":
            st.success("Read past questions, study early, sleep well before exam, read questions well, answer easy ones first!")
        elif q == "How do I focus?":
            st.success("Keep your phone away, study for 25 minutes, rest 5 minutes. Drink water. One topic at a time!")
        elif q == "How do I write a good essay?":
            st.success("Start with introduction, then 3 points in the middle, end with conclusion. Use simple English. Check your spelling!")

# BRANCH 4 - HEALTH
elif branch == "❤️ Health":
    st.header("❤️ Health")
    st.write("Your health matters!")
    q = st.selectbox("How are you feeling?", [
        "I have headache",
        "I have fever",
        "I feel tired",
        "How do I stay healthy?",
        "I can't sleep"
    ])
    if st.button("Ask LibraBot", key="b4"):
        if q == "I have headache":
            st.success("Drink water, rest in a quiet place, don't press phone too much. If it continues, see a doctor.")
        elif q == "I have fever":
            st.success("Drink plenty water, rest. If fever is high or continues for 2 days, go to hospital quickly.")
        elif q == "I feel tired":
            st.success("You may need rest, water, and good food. Sleep early tonight. Don't stress too much.")
        elif q == "How do I stay healthy?":
            st.success("Drink water, eat vegetables, exercise small, sleep 7-8 hours, wash your hands, don't smoke.")
        elif q == "I can't sleep":
            st.success("Keep phone away 30 minutes before bed, don't drink coffee at night, sleep in dark quiet room, pray and relax.")

# BRANCH 5 - LOVE & FAMILY
elif branch == "💕 Love & Family":
    st.header("💕 Love & Family")
    st.write("Love, family, and heart matters!")
    q = st.selectbox("What do you need?", [
        "I like someone, what do I do?",
        "My partner is angry with me",
        "My family is fighting",
        "How do I make my relationship strong?",
        "I miss someone"
    ])
    if st.button("Ask LibraBot", key="b5"):
        if q == "I like someone, what do I do?":
            st.success("Be yourself, be kind, talk to them, be a good friend first. Don't rush. Real love grows slowly. ❤️")
        elif q == "My partner is angry with me":
            st.success("Say sorry if you are wrong. Listen calmly, don't shout. Talk gently, hug them, and fix it together.")
        elif q == "My family is fighting":
            st.success("Stay calm, don't take sides, pray for peace. Talk with love, not anger. Family is important.")
        elif q == "How do I make my relationship strong?":
            st.success("Talk every day, trust each other, respect each other, forgive quickly, and pray together.")
        elif q == "I miss someone":
            st.success("Call them, send a message, tell them you miss them. Distance doesn't kill real love. 🤗")

# BRANCH 6 - MONEY & DAILY LIFE
elif branch == "💰 Money & Daily Life":
    st.header("💰 Money & Daily Life")
    st.write("Money tips for everyday life!")
    q = st.selectbox("What do you need?", [
        "How do I save money?",
        "How do I make money?",
        "How do I budget my salary?",
        "I am broke, what do I do?",
        "How do I stop spending too much?"
    ])
    if st.button("Ask LibraBot", key="b6"):
        if q == "How do I save money?":
            st.success("Save first when money comes, even if it's small. Keep it where you cannot touch it easily. Little by little becomes big!")
        elif q == "How do I make money?":
            st.success("Sell something, learn a skill, do small jobs, help people. Start with what you have and what you know!")
        elif q == "How do I budget my salary?":
            st.success("50% for needs, 30% for wants, 20% for savings. Write it down. Don't spend more than you earn.")
        elif q == "I am broke, what do I do?":
            st.success("Don't panic. Eat what you have, don't borrow anyhow, look for small work, ask for help if you need. This time will pass.")
        elif q == "How do I stop spending too much?":
            st.success("Don't go to market hungry, don't buy because others buy, wait 1 day before buying, delete shopping apps if needed.")

# BRANCH 7 - PRAYER & MOTIVATION
elif branch == "🙏 Prayer & Motivation":
    st.header("🙏 Prayer & Motivation")
    st.write("Be strong, keep going!")
    q = st.selectbox("What do you need?", [
        "I need motivation",
        "Pray for me",
        "I want to give up",
        "Morning prayer",
        "Night prayer"
    ])
    if st.button("Ask LibraBot", key="b7"):
        if q == "I need motivation":
            st.success("You are stronger than you think! You have come this far. Don't stop now. Little by little, you will win! 💪")
        elif q == "Pray for me":
            st.success("God bless you, God guide you, God provide for you, God protect you. Your story will be sweet in Jesus name. Amen! 🙏")
        elif q == "I want to give up":
            st.success("Please don't give up. Rest if you are tired, but don't quit. Your breakthrough is near. Keep pushing!")
        elif q == "Morning prayer":
            st.success("Thank you God for a new day. Bless my work, bless my family, protect me today. Let today be good. Amen! ☀️")
        elif q == "Night prayer":
            st.success("Thank you God for today. Forgive me, protect me as I sleep, give me peace. Tomorrow will be better. Amen! 🌙")

# BRANCH 8 - FUN & GAMES
elif branch == "🎮 Fun & Games":
    st.header("🎮 Fun & Games")
    st.write("Let's have fun!")
    q = st.selectbox("What do you want?", [
        "Tell me a joke",
        "Guess a number game",
        "Riddle me",
        "Pick a random fun activity",
        "Motivate me with fun"
    ])
    if st.button("Ask LibraBot", key="b8"):
        if q == "Tell me a joke":
            st.success("Why did the tomato turn red? Because it saw the salad dressing! 😂")
        elif q == "Guess a number game":
            st.success("I'm thinking of a number between 1 and 10... It's 7! Did you guess it? Try again!")
        elif q == "Riddle me":
            st.success("What has keys but can't open locks? A piano! 🎹 Did you get it?")
        elif q == "Pick a random fun activity":
            st.success("Dance to your favourite song for 2 minutes! Go! 💃🕺")
        elif q == "Motivate me with fun":
            st.success("You are a superstar! Even your shadow is dancing because of you! 😎")

# BRANCH 9 - FOOD & HOME
elif branch == "🍔 Food & Home":
    st.header("🍔 Food & Home")
    st.write("Cook, clean, and take care of home!")
    q = st.selectbox("What do you want?", [
        "What should I cook today?",
        "How do I store food?",
        "How do I clean my house fast?",
        "How do I save gas while cooking?",
        "What food is good for my health?"
    ])
    if st.button("Ask LibraBot", key="b9"):
        if q == "What should I cook today?":
            st.success("Try Jollof Rice + Chicken + Plantain. Simple, sweet, everybody loves it! 🍚🍗")
        elif q == "How do I store food?":
            st.success("Keep cooked food in fridge, cover it well. Don't keep it outside for more than 2 hours. Reheat well before eating.")
        elif q == "How do I clean my house fast?":
            st.success("Start from bedroom, then sitting room, then kitchen, then toilet last. Put music on, 30 minutes and you are done! 🎵")
        elif q == "How do I save gas while cooking?":
            st.success("Cover your pot when cooking, use small water, don't open pot too much. It cooks faster and saves gas!")
        elif q == "What food is good for my health?":
            st.success("Eat more vegetables, fruits, beans, fish, and drink water. Less sugar, less fried food, less salt.")

# BRANCH 10 - HELP & SAFETY
elif branch == "🆘 Help & Safety":
    st.header("🆘 Help & Safety")
    st.write("Stay safe, stay smart!")
    q = st.selectbox("What do you need help with?", [
        "I feel unsafe",
        "Someone is scamming me",
        "I lost my phone",
        "Emergency numbers in Nigeria",
        "How do I stay safe online?"
    ])
    if st.button("Ask LibraBot", key="b10"):
        if q == "I feel unsafe":
            st.error("Go to a safe place now. Tell someone you trust. If you are in danger, call for help immediately. You are not alone.")
        elif q == "Someone is scamming me":
            st.warning("Stop! Don't send money. Don't share your OTP or bank code. Block the person. Tell someone you trust.")
        elif q == "I lost my phone":
            st.success("Borrow a phone, call your number. Tell your bank to block your account. Go to police if you need to. Don't panic.")
        elif q == "Emergency numbers in Nigeria":
            st.info("Police: 112 or 199 | Ambulance: 112 | Fire Service: 112 | Save these numbers!")
        elif q == "How do I stay safe online?":
            st.success("Never share your password or OTP. Don't click strange links. Don't send money to strangers. If it looks too good, it's scam!")

st.write("---")
st.write("Made with ❤️ by Prince Faisal - LibraBot")
