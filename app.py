from flask import Flask, request, jsonify
from datetime import datetime
import random
import re

app = Flask(__name__)

# Cricket knowledge base
CRICKET_DATA = {
    'teams': {
        'india': {'captain': 'Rohit Sharma', 'coach': 'Rahul Dravid', 'ranking': 1},
        'australia': {'captain': 'Pat Cummins', 'coach': 'Andrew McDonald', 'ranking': 2},
        'england': {'captain': 'Ben Stokes', 'coach': 'Brendon McCullum', 'ranking': 3},
        'pakistan': {'captain': 'Babar Azam', 'coach': 'Mickey Arthur', 'ranking': 5},
        'new zealand': {'captain': 'Kane Williamson', 'coach': 'Gary Stead', 'ranking': 4},
        'south africa': {'captain': 'Temba Bavuma', 'coach': 'Rob Walter', 'ranking': 6},
        'sri lanka': {'captain': 'Dasun Shanaka', 'coach': 'Chris Silverwood', 'ranking': 7},
        'bangladesh': {'captain': 'Shakib Al Hasan', 'coach': 'Chandika Hathurusingha', 'ranking': 8},
    },
    'players': {
        'virat kohli': {'team': 'India', 'role': 'Batsman', 'stats': '70+ centuries, ODI legend'},
        'rohit sharma': {'team': 'India', 'role': 'Batsman', 'stats': 'Most T20I centuries (5)'},
        'steve smith': {'team': 'Australia', 'role': 'Batsman', 'stats': 'Test average 58+'},
        'ben stokes': {'team': 'England', 'role': 'All-rounder', 'stats': 'World Cup hero 2019'},
        'babar azam': {'team': 'Pakistan', 'role': 'Batsman', 'stats': 'Consistent run scorer'},
        'kane williamson': {'team': 'New Zealand', 'role': 'Batsman', 'stats': 'Classical technique'},
        'jasprit bumrah': {'team': 'India', 'role': 'Bowler', 'stats': 'Yorker specialist'},
        'pat cummins': {'team': 'Australia', 'role': 'Bowler', 'stats': 'Test captain'},
    },
    'tournaments': {
        'world cup': 'ODI World Cup - held every 4 years, 50 overs format',
        't20 world cup': 'T20 World Cup - held every 2 years, 20 overs format',
        'champions trophy': 'ICC Champions Trophy - top 8 teams compete',
        'wc': 'ODI World Cup - held every 4 years',
        'ipl': 'Indian Premier League - T20 franchise tournament',
    }
}

CRICKET_FACTS = [
    "🏏 The first Cricket World Cup was held in 1975 in England",
    "🏆 Australia has won the most World Cups (5 times)",
    "⚡ The fastest century in ODI cricket was scored by AB de Villiers in 31 balls",
    "🎯 Sachin Tendulkar holds the record for most international runs (34,357)",
    "🔥 Lasith Malinga has taken 4 wickets in 4 balls twice in his career",
    "🌟 Brian Lara holds the record for highest Test score (400 not out)",
    "💯 Rohit Sharma has the highest individual ODI score (264)",
    "🏏 The longest cricket match lasted 12 days (Test match in 1939)",
    "⚡ Shoaib Akhtar bowled the fastest ball ever recorded at 161.3 km/h",
    "🎯 MS Dhoni is the only captain to win all three ICC trophies",
]

def get_cricket_response(message):
    """Generate intelligent cricket-related responses"""
    msg = message.lower().strip()
    
    # Greetings
    if any(word in msg for word in ['hi', 'hello', 'hey', 'greetings', 'namaste']):
        greetings = [
            "🏏 Hello! Welcome to ICC Cricket Chatbot! I'm here to answer all your cricket queries. Ask me about teams, players, tournaments, or cricket facts!",
            "👋 Hey there cricket fan! Ready to talk about the gentleman's game? Ask me anything!",
            "🌟 Namaste! Welcome to your cricket knowledge hub. What would you like to know?"
        ]
        return random.choice(greetings)
    
    # Thanks
    if any(word in msg for word in ['thank', 'thanks', 'thx']):
        return "😊 You're welcome! Feel free to ask me anything else about cricket! 🏏"
    
    # Facts
    if 'fact' in msg or 'tell me something' in msg or 'interesting' in msg:
        return random.choice(CRICKET_FACTS)
    
    # Teams - check for specific teams
    for team, info in CRICKET_DATA['teams'].items():
        if team in msg:
            response = f"🏏 **{team.upper()}**\n\n"
            response += f"👨‍✈️ Captain: {info['captain']}\n"
            response += f"🎯 Coach: {info['coach']}\n"
            response += f"📊 ICC Test Ranking: #{info['ranking']}"
            return response
    
    # Players - check for specific players
    for player, info in CRICKET_DATA['players'].items():
        if player in msg:
            response = f"⭐ **{player.upper()}**\n\n"
            response += f"🌍 Team: {info['team']}\n"
            response += f"🎯 Role: {info['role']}\n"
            response += f"📊 Notable: {info['stats']}"
            return response
    
    # Tournaments
    for tournament, desc in CRICKET_DATA['tournaments'].items():
        if tournament in msg:
            return f"🏆 **{tournament.upper()}**\n\n{desc}"
    
    # Rankings
    if 'ranking' in msg or 'rank' in msg or 'top team' in msg:
        return "📊 **ICC Test Rankings (Top 5)**:\n\n1️⃣ India\n2️⃣ Australia\n3️⃣ England\n4️⃣ New Zealand\n5️⃣ Pakistan\n\n🏆 These rankings change based on recent performance!"
    
    # Rules
    if 'rule' in msg or 'how to play' in msg or 'basics' in msg:
        return "📖 **Cricket Basics**:\n\n🏏 Two teams of 11 players each\n🎯 Batting team tries to score runs\n⚡ Bowling team tries to take wickets\n🏆 Team with most runs wins!\n\n**Formats:**\n• Test: 5 days\n• ODI: 50 overs\n• T20: 20 overs"
    
    # Records
    if 'record' in msg or 'highest' in msg or 'most' in msg:
        records = [
            "📊 **Amazing Cricket Records:**\n\n🎯 Most ODI runs: Sachin Tendulkar (18,426)\n🏏 Highest Test score: Brian Lara (400*)\n⚡ Most Test wickets: Muttiah Muralitharan (800)\n🔥 Fastest ODI century: AB de Villiers (31 balls)",
            "🏆 **World Cup Records:**\n\n💯 Most runs in WC: Sachin Tendulkar (2,278)\n⚡ Most wickets in WC: Glenn McGrath (71)\n🎯 Highest WC score: Rohit Sharma (264 vs Sri Lanka)"
        ]
        return random.choice(records)
    
    # Format differences
    if 'difference' in msg or 'test vs odi' in msg or 'format' in msg:
        return "🏏 **Cricket Formats:**\n\n**Test Cricket:**\n• 5 days, unlimited overs\n• Red ball, white clothing\n• Traditional format\n\n**ODI (One Day):**\n• 50 overs per side\n• White ball, colored clothing\n• Limited overs\n\n**T20:**\n• 20 overs per side\n• Fast-paced action\n• Most entertaining!"
    
    # Who is best/greatest
    if 'best' in msg or 'greatest' in msg or 'goat' in msg:
        return "🌟 **Cricket Legends:**\n\n🏏 Sachin Tendulkar - Master Blaster\n👑 Sir Don Bradman - The Don (Test avg: 99.94)\n⚡ Virat Kohli - Modern chase master\n🎯 Brian Lara - Stylish genius\n🔥 Jacques Kallis - Greatest all-rounder\n\nEach era has its own legends! 🏆"
    
    # IPL
    if 'ipl' in msg:
        return "🏏 **Indian Premier League (IPL)**:\n\n💰 World's richest cricket league\n⚡ T20 franchise tournament\n🏆 10 teams compete annually\n🌟 Features international superstars\n📺 Most watched cricket league globally!\n\n**Most successful:** Mumbai Indians (5 titles)"
    
    # Help
    if 'help' in msg or 'what can you do' in msg or 'options' in msg:
        return "🤖 **I can help you with:**\n\n✅ Team information (India, Australia, etc.)\n✅ Player statistics and info\n✅ Tournament details (World Cup, T20, etc.)\n✅ Cricket facts and trivia\n✅ ICC rankings\n✅ Cricket rules and formats\n✅ Records and achievements\n\nJust ask me anything about cricket! 🏏"
    
    # Bye
    if any(word in msg for word in ['bye', 'goodbye', 'see you', 'later']):
        return "👋 Goodbye cricket fan! Come back anytime to talk about cricket! May your team always win! 🏏🏆"
    
    # Default response with suggestions
    return "🏏 I'm not sure about that specific query. Try asking me about:\n\n• Cricket teams (India, Australia, England, Pakistan, etc.)\n• Famous players (Virat Kohli, Rohit Sharma, Steve Smith, etc.)\n• Tournaments (World Cup, T20 World Cup, IPL)\n• Cricket facts, records, or rankings\n• Cricket rules and formats\n\nType 'help' to see all options! 😊"

# HTML Template embedded in Python

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ICC Cricket Chatbot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 900px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
            animation: slideUp 0.5s ease-out;
        }

        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .header {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 25px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .header::before {
            content: '🏏';
            position: absolute;
            font-size: 150px;
            opacity: 0.1;
            top: -30px;
            right: -20px;
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-20px); }
        }

        .header h1 {
            font-size: 32px;
            margin-bottom: 5px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        }

        .header p {
            font-size: 14px;
            opacity: 0.9;
        }

        .chat-container {
            height: 500px;
            overflow-y: auto;
            padding: 25px;
            background: linear-gradient(to bottom, #f5f7fa 0%, #e8ecf1 100%);
            display: flex;
            flex-direction: column;
            gap: 15px;
        }

        .chat-container::-webkit-scrollbar {
            width: 8px;
        }

        .chat-container::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 10px;
        }

        .chat-container::-webkit-scrollbar-thumb {
            background: #667eea;
            border-radius: 10px;
        }

        .message {
            display: flex;
            gap: 10px;
            animation: messageSlide 0.3s ease-out;
        }

        @keyframes messageSlide {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .message.user {
            flex-direction: row-reverse;
        }

        .message.user .message-content {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .avatar {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            flex-shrink: 0;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }

        .bot-avatar {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }

        .user-avatar {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        }

        .message-content {
            max-width: 70%;
            padding: 15px 18px;
            border-radius: 18px;
            background: white;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            line-height: 1.6;
            white-space: pre-wrap;
            word-wrap: break-word;
        }

        .timestamp {
            font-size: 11px;
            color: #999;
            margin-top: 5px;
        }

        .typing-indicator {
            display: none;
            align-items: center;
            gap: 10px;
            padding: 10px 25px;
        }

        .typing-indicator.active {
            display: flex;
        }

        .typing-dots {
            display: flex;
            gap: 4px;
            padding: 12px 16px;
            background: white;
            border-radius: 18px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }

        .typing-dots span {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #667eea;
            animation: typing 1.4s infinite;
        }

        .typing-dots span:nth-child(2) {
            animation-delay: 0.2s;
        }

        .typing-dots span:nth-child(3) {
            animation-delay: 0.4s;
        }

        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
                opacity: 0.7;
            }
            30% {
                transform: translateY(-10px);
                opacity: 1;
            }
        }

        .input-container {
            padding: 20px 25px;
            background: white;
            border-top: 1px solid #e0e0e0;
            display: flex;
            gap: 12px;
        }

        #userInput {
            flex: 1;
            padding: 14px 18px;
            border: 2px solid #e0e0e0;
            border-radius: 25px;
            font-size: 15px;
            outline: none;
            transition: all 0.3s ease;
        }

        #userInput:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }

        #sendBtn {
            padding: 14px 28px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            font-size: 15px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }

        #sendBtn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        }

        #sendBtn:active {
            transform: translateY(0);
        }

        #sendBtn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .quick-actions {
            padding: 15px 25px;
            background: #f8f9fa;
            border-top: 1px solid #e0e0e0;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            justify-content: center;
        }

        .quick-btn {
            padding: 8px 16px;
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            border-radius: 20px;
            font-size: 13px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: 600;
        }

        .quick-btn:hover {
            background: #667eea;
            color: white;
            transform: scale(1.05);
        }

        .welcome-message {
            text-align: center;
            color: #666;
            padding: 40px 20px;
        }

        .welcome-message h2 {
            color: #667eea;
            margin-bottom: 10px;
            font-size: 24px;
        }

        .welcome-message p {
            margin-bottom: 15px;
            line-height: 1.6;
        }

        .welcome-emojis {
            font-size: 32px;
            margin: 20px 0;
        }

        @media (max-width: 768px) {
            .container {
                max-width: 100%;
                border-radius: 0;
            }

            .header h1 {
                font-size: 24px;
            }

            .chat-container {
                height: 400px;
            }

            .message-content {
                max-width: 85%;
            }

            .quick-actions {
                gap: 8px;
            }

            .quick-btn {
                font-size: 12px;
                padding: 6px 12px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏏 ICC Cricket Chatbot</h1>
            <p>Your Ultimate Cricket Companion</p>
        </div>

        <div class="chat-container" id="chatContainer">
            <div class="welcome-message">
                <div class="welcome-emojis">🏏 🏆 ⚡</div>
                <h2>Welcome to ICC Cricket Hub!</h2>
                <p>Ask me anything about cricket - teams, players, tournaments, records, or fun facts!</p>
                <p style="font-size: 13px; opacity: 0.8;">Try the quick actions below or type your question</p>
            </div>
        </div>

        <div class="typing-indicator" id="typingIndicator">
            <div class="avatar bot-avatar">🏏</div>
            <div class="typing-dots">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>

        <div class="quick-actions">
            <button class="quick-btn" onclick="sendQuickMessage('Tell me a cricket fact')">🎯 Cricket Fact</button>
            <button class="quick-btn" onclick="sendQuickMessage('India team info')">🇮🇳 Team India</button>
            <button class="quick-btn" onclick="sendQuickMessage('Tell me about Virat Kohli')">⭐ Virat Kohli</button>
            <button class="quick-btn" onclick="sendQuickMessage('ICC rankings')">📊 Rankings</button>
            <button class="quick-btn" onclick="sendQuickMessage('World Cup info')">🏆 World Cup</button>
            <button class="quick-btn" onclick="sendQuickMessage('Cricket records')">📈 Records</button>
        </div>

        <div class="input-container">
            <input type="text" id="userInput" placeholder="Ask me about cricket..." onkeypress="handleKeyPress(event)">
            <button id="sendBtn" onclick="sendMessage()">Send 🚀</button>
        </div>
    </div>

    <script>
        const chatContainer = document.getElementById('chatContainer');
        const userInput = document.getElementById('userInput');
        const sendBtn = document.getElementById('sendBtn');
        const typingIndicator = document.getElementById('typingIndicator');

        function addMessage(text, isUser) {
            const welcomeMsg = document.querySelector('.welcome-message');
            if (welcomeMsg) {
                welcomeMsg.remove();
            }

            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
            
            const avatar = document.createElement('div');
            avatar.className = `avatar ${isUser ? 'user-avatar' : 'bot-avatar'}`;
            avatar.textContent = isUser ? '👤' : '🏏';
            
            const contentDiv = document.createElement('div');
            const messageContent = document.createElement('div');
            messageContent.className = 'message-content';
            messageContent.textContent = text;
            
            const timestamp = document.createElement('div');
            timestamp.className = 'timestamp';
            timestamp.textContent = new Date().toLocaleTimeString('en-US', { 
                hour: '2-digit', 
                minute: '2-digit' 
            });
            
            contentDiv.appendChild(messageContent);
            contentDiv.appendChild(timestamp);
            
            messageDiv.appendChild(avatar);
            messageDiv.appendChild(contentDiv);
            
            chatContainer.appendChild(messageDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function showTyping() {
            typingIndicator.classList.add('active');
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function hideTyping() {
            typingIndicator.classList.remove('active');
        }

        async function sendMessage() {
            const message = userInput.value.trim();
            if (!message) {
                userInput.focus();
                return;
            }

            addMessage(message, true);
            userInput.value = '';
            sendBtn.disabled = true;
            showTyping();

            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ message: message })
                });

                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }

                const data = await response.json();
                
                setTimeout(() => {
                    hideTyping();
                    addMessage(data.response, false);
                    sendBtn.disabled = false;
                    userInput.focus();
                }, 800);
            } catch (error) {
                console.error('Error:', error);
                hideTyping();
                addMessage('Sorry, something went wrong. Please try again! 😔', false);
                sendBtn.disabled = false;
                userInput.focus();
            }
        }

        function sendQuickMessage(message) {
            userInput.value = message;
            sendMessage();
        }

        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }

        window.onload = () => {
            userInput.focus();
        };
    </script>
</body>
</html>


@app.route('/')
def home():
    """Serve the main HTML page"""
    return HTML_TEMPLATE

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({'error': 'No message provided'}), 400
        
        user_message = data['message'].strip()
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        bot_response = get_cricket_response(user_message)
        
        return jsonify({
            'response': bot_response,
            'timestamp': datetime.now().strftime('%H:%M')
        })
    
    except Exception as e:
        print(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': 'Sorry, something went wrong. Please try again.'
        }), 500

if __name__ == '__main__':
    print("=" * 50)
    print("🏏 ICC CRICKET CHATBOT")
    print("=" * 50)
    print("✅ Server starting...")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("💬 Start chatting about cricket!")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)