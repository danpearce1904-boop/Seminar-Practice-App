# Seminar Practice Assistant 🌱

A web application to help Chinese international students practice discussing climate change and sustainability in China before attending seminars.

## Features

- 💬 AI-powered conversation practice
- 🎯 Focused on sustainability topics in China
- 📚 Built-in discussion tips and academic phrases
- 🌐 Accessible from any device with internet
- 🆓 Free to use (only pay for API usage)

## Quick Start

### Option 1: Deploy on Streamlit Cloud (Recommended - FREE)

1. Fork this repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select this repository
6. Set main file path to: `app.py`
7. Add your Anthropic API key in "Advanced settings" → "Secrets":
   ```
   ANTHROPIC_API_KEY = "your-key-here"
   ```
8. Click "Deploy"!

### Option 2: Run Locally

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
4. Enter your Anthropic API key in the sidebar

## Getting an Anthropic API Key

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up or log in
3. Navigate to "API Keys"
4. Click "Create Key"
5. Copy your key (starts with `sk-ant-...`)

**Note:** Anthropic provides free trial credits. After that, costs are approximately $0.003 per conversation turn (very affordable for educational use).

## How to Use

1. Open the app
2. Enter your API key (if not already configured)
3. Start typing your thoughts on sustainability in China
4. Practice using academic discussion phrases
5. Engage with follow-up questions
6. Try agreeing and disagreeing respectfully

## Discussion Topics

- China's renewable energy investments
- Air quality improvements in major cities
- Electric vehicle adoption and policy
- Belt and Road environmental impacts
- Cultural attitudes toward climate change
- Balancing economic growth with environmental protection
- Individual vs collective responsibility
- International climate cooperation

## Cost

- **Streamlit Cloud Hosting:** FREE
- **Anthropic API Usage:** ~$0.05-0.15 per 20-minute practice session
- Extremely affordable for educational purposes

## Future Enhancements

Potential additions:
- 🎤 Voice input (speech recognition)
- 🔊 Voice output (text-to-speech)
- 👤 Avatar visualization
- 📊 Progress tracking
- 📝 Session summaries
- 🌍 Additional topic areas

## Technical Details

- **Frontend:** Streamlit (Python web framework)
- **AI Model:** Claude Sonnet 4 (Anthropic)
- **Deployment:** Streamlit Community Cloud
- **Language:** Python 3.9+

## Support

For issues or questions:
1. Check the troubleshooting section in the app
2. Review Anthropic's documentation: https://docs.anthropic.com
3. Review Streamlit's documentation: https://docs.streamlit.io

## License

Free to use and modify for educational purposes.

## Acknowledgments

Built to support Chinese international students in developing confidence for academic seminar participation.
