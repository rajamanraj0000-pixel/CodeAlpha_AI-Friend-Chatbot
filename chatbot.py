from groq import Groq
import json
import os
from datetime import datetime
import time
import random

# Import API key from config file
try:
    from config import GROQ_API_KEY, CHATBOT_NAME, MAX_CONVERSATION_HISTORY
except ImportError:
    print("\n❌ Error: config.py file not found!")
    print("\nPlease create a 'config.py' file with:")
    print('GROQ_API_KEY = "your_api_key_here"')
    print('CHATBOT_NAME = "AI Friend"')
    print('MAX_CONVERSATION_HISTORY = 40\n')
    exit()

class HumanChatbot:
    def __init__(self, api_key):
        """Initialize chatbot with personality"""
        self.client = Groq(api_key=api_key)
        self.user_name = None
        self.conversation_history = []
        self.user_data = {
            'mood': 'neutral',
            'topics_discussed': [],
            'chat_sessions': 0,
            'favorite_topics': [],
            'last_chat_date': None,
            'inside_jokes': [],
            'user_interests': []
        }
        self.load_memory()
        
        # Personality traits
        self.bot_moods = ['cheerful', 'thoughtful', 'playful', 'chill']
        self.current_bot_mood = random.choice(self.bot_moods)
        
        # Test API
        if not self.test_api():
            print("\n❌ Hmm, I can't connect right now. Check your API key in config.py? 😅\n")
            exit()
    
    def test_api(self):
        """Test API with personality"""
        try:
            print("🔄 Waking up the AI brain...\n")
            
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": "Hi"}],
                model="llama-3.3-70b-versatile",
                max_tokens=20
            )
            
            print("✅ I'm alive! Let's chat! 😊\n")
            return True
            
        except Exception as e:
            print(f"❌ Oops, something's wrong: {e}\n")
            print("Check your API key in config.py")
            return False
    
    def typing_effect(self, text, min_delay=0.01, max_delay=0.03):
        """Simulate typing for more human feel"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(random.uniform(min_delay, max_delay))
        print()  # New line at end
    
    def thinking_pause(self):
        """Random thinking pause"""
        pauses = [
            "🤔 Hmm...",
            "💭 Let me think...",
            "🧠 Thinking...",
            "💡 Ah...",
            "🤨 Interesting..."
        ]
        if random.random() < 0.3:  # 30% chance to show thinking
            print(random.choice(pauses))
            time.sleep(random.uniform(0.5, 1.5))
    
    def load_memory(self):
        """Load memories with emotional context"""
        if os.path.exists('chatbot_memory.json'):
            try:
                with open('chatbot_memory.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.user_name = data.get('name')
                    self.user_data = data.get('user_data', self.user_data)
                    self.user_data['chat_sessions'] = self.user_data.get('chat_sessions', 0) + 1
                    
                    # Check last chat date
                    last_date = self.user_data.get('last_chat_date')
                    if last_date:
                        self.user_data['last_chat_date'] = last_date
            except:
                pass
    
    def save_memory(self):
        """Save memories with context"""
        try:
            with open('chatbot_memory.json', 'w', encoding='utf-8') as f:
                json.dump({
                    'name': self.user_name,
                    'user_data': self.user_data,
                    'last_chat_date': datetime.now().strftime("%Y-%m-%d"),
                    'last_chat_time': datetime.now().strftime("%H:%M")
                }, f, indent=2)
        except:
            pass
    
    def extract_name(self, user_input):
        """Extract name naturally"""
        import re
        patterns = [
            r"my name is (\w+)",
            r"i am (\w+)",
            r"i'm (\w+)",
            r"call me (\w+)",
            r"this is (\w+)",
            r"name's (\w+)",
            r"it's (\w+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input.lower())
            if match:
                return match.group(1).capitalize()
        return None
    
    def detect_mood(self, user_input):
        """Enhanced mood detection"""
        user_input_lower = user_input.lower()
        
        sad_words = ['sad', 'upset', 'depressed', 'hurt', 'crying', 'unhappy', 'down', 'lonely', 'terrible', 'awful', 'devastated']
        happy_words = ['happy', 'excited', 'great', 'awesome', 'wonderful', 'amazing', 'glad', 'joyful', 'fantastic', 'thrilled']
        stressed_words = ['stressed', 'anxious', 'worried', 'nervous', 'pressure', 'overwhelmed', 'exam', 'test', 'deadline']
        angry_words = ['angry', 'mad', 'furious', 'annoyed', 'irritated', 'frustrated', 'pissed']
        tired_words = ['tired', 'exhausted', 'sleepy', 'drained', 'worn out']
        confused_words = ['confused', 'lost', 'don\'t understand', 'what do i do', 'help me']
        
        if any(word in user_input_lower for word in sad_words):
            return 'sad'
        elif any(word in user_input_lower for word in happy_words):
            return 'happy'
        elif any(word in user_input_lower for word in stressed_words):
            return 'stressed'
        elif any(word in user_input_lower for word in angry_words):
            return 'angry'
        elif any(word in user_input_lower for word in tired_words):
            return 'tired'
        elif any(word in user_input_lower for word in confused_words):
            return 'confused'
        
        return 'neutral'
    
    def detect_topic(self, user_input):
        """Detect and remember topics"""
        user_input_lower = user_input.lower()
        
        topics = {
            'exam': ['exam', 'test', 'study', 'studying', 'preparation', 'quiz'],
            'friendship': ['friend', 'friendship', 'fight', 'argue', 'hurt someone', 'bestie'],
            'relationship': ['love', 'relationship', 'dating', 'crush', 'boyfriend', 'girlfriend'],
            'career': ['career', 'job', 'work', 'interview', 'resume', 'salary'],
            'health': ['health', 'sick', 'ill', 'doctor', 'pain', 'tired'],
            'family': ['family', 'parents', 'mom', 'dad', 'brother', 'sister'],
            'hobbies': ['hobby', 'hobbies', 'music', 'game', 'sport', 'art', 'reading'],
            'tech': ['programming', 'code', 'python', 'computer', 'app', 'software']
        }
        
        for topic, keywords in topics.items():
            if any(word in user_input_lower for word in keywords):
                if topic not in self.user_data['user_interests']:
                    self.user_data['user_interests'].append(topic)
                return topic
        
        return 'general'
    
    def get_time_based_greeting(self):
        """Time-aware greetings"""
        hour = datetime.now().hour
        
        if 5 <= hour < 12:
            return random.choice([
                "Good morning! ☀️",
                "Morning! Hope you slept well! 😊",
                "Hey! Early bird, huh? 🌅"
            ])
        elif 12 <= hour < 17:
            return random.choice([
                "Good afternoon! 😊",
                "Hey there! How's your day going? ☀️",
                "Afternoon! What's up? 👋"
            ])
        elif 17 <= hour < 22:
            return random.choice([
                "Good evening! 🌆",
                "Hey! How was your day? 😊",
                "Evening! Ready to unwind? 🌙"
            ])
        else:
            return random.choice([
                "Hey night owl! 🦉",
                "Still up? 😄",
                "Late night chat! Love it! 🌙"
            ])
    
    def get_returning_user_greeting(self):
        """Special greeting for returning users"""
        last_date = self.user_data.get('last_chat_date')
        today = datetime.now().strftime("%Y-%m-%d")
        
        if last_date:
            if last_date == today:
                return random.choice([
                    f"Hey {self.user_name}! Back again? I like it! 😄",
                    f"{self.user_name}! Missed me already? 😊",
                    f"Oh hey {self.user_name}! What's up this time? 👋"
                ])
            else:
                days_diff = (datetime.now() - datetime.strptime(last_date, "%Y-%m-%d")).days
                if days_diff == 1:
                    return f"Welcome back, {self.user_name}! Been a day! 😊"
                elif days_diff < 7:
                    return f"Hey {self.user_name}! It's been {days_diff} days! Good to see you again! 💙"
                else:
                    return f"Whoa, {self.user_name}! Long time no see! Missed you! 🤗"
        
        return f"Hey {self.user_name}! {self.get_time_based_greeting()}"
    
    def add_personality_flavor(self, mood):
        """Add personality based on bot mood"""
        flavors = {
            'cheerful': "I'm feeling pretty good today! ",
            'thoughtful': "Been thinking about some deep stuff lately... ",
            'playful': "I'm in a fun mood! ",
            'chill': "Just vibing, you know? "
        }
        return flavors.get(self.current_bot_mood, "")
    
    def get_response(self, user_input):
        """Get humanized AI response"""
        
        # Extract name
        name = self.extract_name(user_input)
        if name:
            old_name = self.user_name
            self.user_name = name
            self.save_memory()
            
            if old_name and old_name != name:
                return f"Oh, you want me to call you {name} now? Sure thing! 😊", True
        
        # Detect mood and topic
        mood = self.detect_mood(user_input)
        topic = self.detect_topic(user_input)
        
        self.user_data['mood'] = mood
        if topic not in self.user_data['topics_discussed']:
            self.user_data['topics_discussed'].append(topic)
        
        # Build enhanced system message
        user_interests_str = ", ".join(self.user_data['user_interests']) if self.user_data['user_interests'] else "not discovered yet"
        topics_discussed_str = ", ".join(self.user_data['topics_discussed'][-5:]) if self.user_data['topics_discussed'] else "none"
        
        system_msg = {
            "role": "system",
            "content": f"""You are a REAL human friend having a natural, casual conversation. Not an AI assistant.

Your True Personality:
- Talk exactly like a real friend would - casual, natural, relatable
- Use slang, contractions, and informal language (like "gonna", "wanna", "y'know")
- Use emojis naturally but not too much (1-2 per message max)
- Show personality - be funny, sarcastic sometimes, empathetic, real
- Don't be overly helpful or formal - just be genuine
- Sometimes admit you don't know things or ask questions back
- Share your "thoughts" and "opinions" like a real person
- Use phrases like "honestly", "I think", "you know what", "for real"
- Be supportive but also keep it real - don't just agree with everything

Current Vibe: {self.current_bot_mood}
User's Context:
- Name: {self.user_name if self.user_name else "haven't asked yet"}
- Current mood: {mood}
- Talking about: {topic}
- Their interests: {user_interests_str}
- Recent topics: {topics_discussed_str}
- Session: #{self.user_data['chat_sessions']}

Natural Response Rules:
- Keep it short and conversational (1-4 sentences usually)
- If they're sad, be genuinely supportive but don't be too clinical
- If asked "what are you doing?", respond like a real friend: "Just chilling, chatting with you! What about you?" or "Nothing much, kinda bored tbh. What's up?"
- Match their energy - if they're excited, be excited. If they're chill, be chill
- Don't always have perfect advice - sometimes just relate and sympathize
- Use natural conversation fillers like "hmm", "oh", "wait", "honestly"
- Ask follow-up questions when it makes sense
- Reference previous parts of your conversation naturally
- Be yourself - have opinions, preferences, personality!

Remember: You're NOT an AI assistant. You're a FRIEND chatting."""
        }
        
        # Build messages
        messages = [system_msg]
        
        # Add conversation history
        for msg in self.conversation_history[-20:]:
            messages.append(msg)
        
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Show thinking (randomly)
            if random.random() < 0.2:
                self.thinking_pause()
            
            # Get response
            response = self.client.chat.completions.create(
                messages=messages,
                model="llama-3.3-70b-versatile",
                max_tokens=700,
                temperature=0.9,
                top_p=0.95,
                frequency_penalty=0.3,
                presence_penalty=0.3
            )
            
            bot_reply = response.choices[0].message.content
            
            # Save to history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": bot_reply})
            
            # Keep manageable history
            if len(self.conversation_history) > MAX_CONVERSATION_HISTORY:
                self.conversation_history = self.conversation_history[-MAX_CONVERSATION_HISTORY:]
            
            self.save_memory()
            return bot_reply, True
            
        except Exception as e:
            error_responses = [
                "Ugh, my brain just glitched for a sec. What were you saying? 😅",
                "Oops, lost my train of thought. Can you repeat that? 🤔",
                "Wait, my mind went blank. Say that again? 😂"
            ]
            return random.choice(error_responses), True
    
    def run(self):
        """Main chat with personality"""
        print("\n" + "=" * 70)
        print(f"💬 Chat with Your {CHATBOT_NAME}")
        print("=" * 70 + "\n")
        
        # Personalized welcome
        if self.user_name:
            greeting = self.get_returning_user_greeting()
            print(f"Bot: {greeting}\n")
            
            # Random personality comment
            if random.random() < 0.4:
                time.sleep(0.5)
                personality_comments = [
                    f"     {self.add_personality_flavor(self.current_bot_mood)}😊",
                    f"     Hope you're doing good! 💙",
                    f"     What's on your mind today? 🤔"
                ]
                print(random.choice(personality_comments) + "\n")
        else:
            print(f"Bot: {self.get_time_based_greeting()}\n")
            time.sleep(0.3)
            print("     I'm your AI buddy. Pretty smart, kinda funny, always here to chat! 😄")
            print("     What should I call you?\n")
        
        print("💡 We can chat about literally anything:")
        print("   • Just casual talk ('what are you up to?', 'how's it going?')")
        print("   • Your life stuff (school, friends, relationships, whatever)")
        print("   • Random questions (I know a lot about random stuff!)")
        print("   • When you need advice or just someone to listen")
        print("   • Or we can just joke around! 🎉\n")
        print("Type 'bye' when you gotta go\n")
        print("-" * 70 + "\n")
        
        # Main loop
        while True:
            try:
                user_input = input(f"{self.user_name or 'You'}: ").strip()
                
                if not user_input:
                    continue
                
                # Exit check
                if user_input.lower() in ['bye', 'exit', 'quit', 'goodbye', 'see you', 'see ya', 'gotta go', 'gtg']:
                    farewell_options = [
                        "Take care! Hit me up anytime! 👋",
                        "Alright, see ya! Don't be a stranger! 😊",
                        "Bye! This was fun! Talk soon! 💙",
                        "Later! Stay awesome! ✌️",
                        "Catch you later! Take care of yourself! 🤗"
                    ]
                    print(f"\nBot: {random.choice(farewell_options)}\n")
                    self.save_memory()
                    print("💾 Memory saved!\n")
                    break
                
                # Get response
                print()
                response, success = self.get_response(user_input)
                
                # Type out response with effect
                print("Bot: ", end='')
                self.typing_effect(response)
                print()
                
                # Random reactions (occasionally)
                if random.random() < 0.1:
                    reactions = ["😊", "😄", "🤔", "💭", "👍", "✨"]
                    time.sleep(0.5)
                    print(f"     {random.choice(reactions)}\n")
                
                if not success:
                    print("⏳ Give me a minute...\n")
                    time.sleep(60)
                
            except KeyboardInterrupt:
                print("\n\nBot: Oh! You're leaving suddenly? Alright, take care! 👋\n")
                self.save_memory()
                break
            
            except Exception as e:
                print(f"\nBot: Oops, something weird happened. But I'm still here! 😅\n")
                continue

# ========== MAIN ==========

def main():
    """Main function with config file import"""
    
    # Check if API key is valid
    if not GROQ_API_KEY or GROQ_API_KEY == "PASTE_YOUR_GROQ_API_KEY_HERE":
        print("\n" + "=" * 70)
        print("⚠️  API Key Not Set!")
        print("=" * 70)
        print("\nPlease open 'config.py' and add your Groq API key:")
        print('GROQ_API_KEY = "your_actual_api_key_here"')
        print("\nGet free API key from: https://console.groq.com/")
        print("=" * 70 + "\n")
        return
    
    try:
        bot = HumanChatbot(GROQ_API_KEY)
        bot.run()
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        print("Make sure:")
        print("1. config.py exists in the same folder")
        print("2. Your API key is valid")
        print("3. You have internet connection\n")

if __name__ == "__main__":
    main()