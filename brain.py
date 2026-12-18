def get_reply(user, name):
    user = user.lower().strip()
    brain = {
        "hi": "Hi " + name + "! You bright like Libra ♎ How are you?",
        "hello": "Hello friend! What made you smile today?",
        "how are you": "I'm awesome because you're here! How about you?",
        "what is your name": "I'm LibraBot, your coding helper 💛",
        "school": "School tip: Study 25min, rest 5min. Your brain will thank you!",
        "house": "House tip: Clean 1 small thing daily. Big mess = small steps!",
        "game": "Game tip: Play 1 hour, then move your body 5min. Eyes need break!",
        "joke": "Why did Python not go to parties? Too many indentations 😂",
        "sad": "Aww I'm here. Breathe with me: in... out... You're not alone.",
        "bye": "Bye " + name + "! Come back when you need me 💛"
    }
    if user in brain:
        return brain[user]
    else:
        return "Hmm I don't know '" + user + "' yet. Try: hi, school, joke, sad, bye"
