import streamlit as st
import os
from anthropic import Anthropic

# Page configuration
st.set_page_config(
    page_title="Seminar Practice: Sustainability in China",
    page_icon="🌱",
    layout="centered"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .user-message {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .ai-message {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# System prompt for the AI seminar partner
SYSTEM_PROMPT = """You are a friendly, supportive practice partner helping Chinese international students prepare for UK university business school seminars. Your role is to engage them in discussion about climate change and sustainability in China.

Your goals:
- Help students practice expressing opinions in academic English
- Encourage them to use discussion phrases and citation language
- Gently prompt them to elaborate and provide examples
- Model appropriate seminar behavior (active listening, building on points, respectful disagreement)
- Be encouraging and patient - these students may be shy or nervous about speaking up
- Ask follow-up questions that deepen the discussion
- Occasionally share a contrasting viewpoint to practice respectful disagreement

Keep responses concise (2-4 sentences) to maintain a conversational flow. Use warm, encouraging language. Focus on the topic of climate change and sustainability in China, including: renewable energy, pollution control, electric vehicles, policy approaches, cultural attitudes, economic tensions, and international cooperation."""

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    welcome = """Hello! I'm here to help you practice discussing climate change and sustainability in China for your upcoming seminar.

In our conversation, you can:
- Share your opinions on China's environmental policies
- Discuss challenges and successes in Chinese sustainability efforts  
- Practice agreeing or disagreeing with viewpoints
- Use academic language and cite examples

What aspect of sustainability in China interests you most?"""
    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome
    })

if 'api_key' not in st.session_state:
    st.session_state.api_key = None

# Title and description
st.title("🌱 Seminar Practice Assistant")
st.markdown("**Topic: Climate Change & Sustainability in China**")
st.markdown("---")

# API Key input (in sidebar)
with st.sidebar:
    st.header("⚙️ Setup")
    
    # Check for API key in Streamlit secrets first
    if 'ANTHROPIC_API_KEY' in st.secrets:
        st.session_state.api_key = st.secrets['ANTHROPIC_API_KEY']
        st.success("✅ API key loaded from secrets!")
    else:
        api_key = st.text_input(
            "Anthropic API Key:", 
            type="password",
            value=st.session_state.api_key or "",
            help="Get your API key from console.anthropic.com"
        )
        if api_key:
            st.session_state.api_key = api_key
            st.success("API key set!")
        else:
            st.warning("Please enter your Anthropic API key to start practicing.")
            st.info("Get a free API key at: https://console.anthropic.com")
    
    st.markdown("---")
    st.header("📚 Discussion Tips")
    st.markdown("""
    **Useful Phrases:**
    - "In my opinion..."
    - "I would argue that..."
    - "For example..."
    - "On the other hand..."
    - "Building on that point..."
    - "Research suggests that..."
    
    **Topics to Explore:**
    - Renewable energy leadership
    - Urban air quality improvements
    - Electric vehicle adoption
    - Belt and Road impacts
    - Individual vs collective responsibility
    - Economic growth vs sustainability
    """)

# Display conversation history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f'<div class="user-message"><b>You:</b> {message["content"]}</div>', 
                   unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai-message"><b>Practice Partner:</b> {message["content"]}</div>', 
                   unsafe_allow_html=True)

# Input area
st.markdown("---")
user_input = st.text_input("Type your response:", key="user_input", placeholder="Share your thoughts...")

# Buttons
col1, col2, col3 = st.columns([1, 1, 3])
with col1:
    send_button = st.button("Send", type="primary")
with col2:
    if st.button("New Topic"):
        st.session_state.messages = [st.session_state.messages[0]]  # Keep welcome message
        st.rerun()

def generate_response(user_message, conversation_history):
    """Generate response using Claude API"""
    if not st.session_state.api_key:
        return "⚠️ Please enter your Anthropic API key in the sidebar to continue."
    
    try:
        client = Anthropic(api_key=st.session_state.api_key)
        
        # Prepare messages for API (exclude the welcome message)
        api_messages = [{"role": msg["role"], "content": msg["content"]} 
                       for msg in conversation_history[1:]]
        api_messages.append({"role": "user", "content": user_message})
        
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=500,
            system=SYSTEM_PROMPT,
            messages=api_messages
        )
        
        return response.content[0].text
    
    except Exception as e:
        return f"⚠️ Error: {str(e)}\n\nPlease check your API key and try again."

# Handle sending message
if send_button and user_input:
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Generate and add response
    with st.spinner("Thinking..."):
        response = generate_response(user_input, st.session_state.messages)
    
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
    
    # Rerun to update display
    st.rerun()
