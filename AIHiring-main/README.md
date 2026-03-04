# AI-Powered Interview Platform 🤖

An intelligent interview preparation system with AI-powered question generation, real-time feedback, resume analysis, and **multilingual support**.

## ✨ Features

### Core Features
- 🎯 **AI-Powered Question Generation** - Personalized questions based on job role and resume
- 🎤 **Voice Input & Recognition** - Answer questions using speech-to-text
- 🗣️ **Text-to-Speech AI Interviewer** - AI reads questions aloud
- 📊 **Real-time Feedback** - Instant scoring and detailed analysis
- 📄 **Resume Analysis** - Extract skills and experience from resumes
- 📹 **Video Interview Mode** - Full camera and microphone integration

### 🌍 Multilingual Support (NEW!)
- **10 Languages Supported**: English, Spanish, French, German, Hindi, Chinese, Japanese, Arabic, Portuguese, Russian
- **Translated Questions**: All interview questions in your language
- **Localized UI**: Complete interface translation
- **Voice in Your Language**: TTS and STT support for multiple languages
- **Translated Feedback**: AI feedback in your preferred language

👉 **[Quick Start Guide for Multilingual Interviews](MULTILINGUAL_QUICKSTART.md)**

## 🚀 Quick Start

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AIHiring-main
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to: `https://localhost:5000`
   - ⚠️ **HTTPS is required** for camera/microphone access

## 📖 Usage

### Basic Interview Flow

1. **Select Language** (Optional)
   - Choose your preferred language from the dropdown in the navigation bar
   - Default is English

2. **Upload Resume** (Optional)
   - Click "Resume Analysis"
   - Upload your PDF resume
   - Get skill extraction and analysis

3. **Start Interview**
   - Select your job role (Software Engineer, Data Scientist, etc.)
   - Enable voice input if desired
   - Click "Start Video Interview"

4. **Answer Questions**
   - Listen to the AI ask questions (or read them)
   - Answer using voice input or typing
   - Get instant feedback and scoring

5. **View Results**
   - See your overall performance
   - Review individual question feedback
   - Get improvement suggestions

## 🌐 Multilingual Features

### Using Multilingual Interviews

```python
# Questions are automatically translated
if lang != 'en':
    questions = multilingual_support.translate_questions(questions, lang)
```

### Supported Languages

| Language | Code | TTS Support | STT Support |
|----------|------|-------------|-------------|
| English | en | ✅ | ✅ |
| Spanish | es | ✅ | ✅ |
| French | fr | ✅ | ✅ |
| German | de | ✅ | ✅ |
| Hindi | hi | ✅ | ✅ |
| Chinese | zh-cn | ✅ | ✅ |
| Japanese | ja | ✅ | ✅ |
| Arabic | ar | ✅ | ✅ |
| Portuguese | pt | ✅ | ✅ |
| Russian | ru | ✅ | ✅ |

### Testing Multilingual Features

```bash
python test_multilingual.py
```

**Learn More:**
- [Detailed Multilingual Guide](MULTILINGUAL_GUIDE.md)
- [Quick Start for Multilingual](MULTILINGUAL_QUICKSTART.md)

## 🛠️ Technical Stack

### Backend
- **Flask** - Web framework
- **Python 3.x** - Core language
- **NLTK** - Natural language processing
- **googletrans** - Translation service
- **langdetect** - Language detection

### Frontend
- **HTML/CSS/JavaScript** - UI
- **Web Speech API** - Voice recognition and TTS
- **MediaDevices API** - Camera and microphone access

### AI & Analysis
- Resume parsing and skill extraction
- Keyword-based answer scoring
- Real-time feedback generation

## 📁 Project Structure

```
AIHiring-main/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── models/
│   ├── ai_interviewer.py      # Interview logic
│   ├── question_generator.py  # Question generation
│   ├── resume_analyzer.py     # Resume analysis
│   └── speech_processor.py    # Speech processing
├── utils/
│   ├── translator.py          # Multilingual support ⭐
│   ├── helpers.py             # Helper functions
│   └── constants.py           # Constants
├── templates/
│   ├── base.html              # Base template
│   ├── index.html             # Home page
│   ├── interview_room.html    # Interview interface
│   └── results.html           # Results page
├── static/
│   ├── css/                   # Stylesheets
│   └── js/
│       └── voice-recognition.js  # Voice recognition ⭐
├── uploads/                   # Resume uploads
├── MULTILINGUAL_GUIDE.md      # Multilingual documentation ⭐
└── MULTILINGUAL_QUICKSTART.md # Quick start guide ⭐
```

## 🎯 Job Roles Supported

- **Software Engineer** - OOP, debugging, code quality questions
- **Data Scientist** - ML, data handling, model validation
- **Product Manager** - (Can be extended)

## ⚙️ Configuration

### Required for Camera/Microphone

The application requires **HTTPS** for camera and microphone access:

1. **Self-signed certificate** (Development):
   ```bash
   openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
   ```

2. The application will auto-generate certificates if not found

3. **Accept the security warning** in your browser (self-signed cert)

### Environment Variables

```python
# config.py
UPLOAD_FOLDER = 'uploads'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
SECRET_KEY = 'your-secret-key-here'
```

## 🧪 Testing

### Run Basic Tests
```bash
python check.py
```

### Test Multilingual Features
```bash
python test_multilingual.py
```

### Manual Testing
1. Test camera/microphone permissions
2. Test voice recognition
3. Test different languages
4. Test resume upload and analysis
5. Test complete interview flow

## 🐛 Troubleshooting

### Common Issues

**Camera/Microphone not working?**
- ✅ Use HTTPS (https://localhost:5000)
- ✅ Grant permissions when prompted
- ✅ Use Chrome or Edge browser
- ✅ Check system privacy settings

**Voice recognition not accurate?**
- ✅ Speak clearly and at normal pace
- ✅ Reduce background noise
- ✅ Check microphone quality
- ✅ Try typing instead

**Translation issues?**
- ✅ Check internet connection
- ✅ Try simpler sentence structures
- ✅ Some technical terms may not translate
- ✅ See [Multilingual Guide](MULTILINGUAL_GUIDE.md)

## 📋 Requirements

```txt
Flask>=2.0.0
nltk>=3.6
googletrans==4.0.0rc1
langdetect>=1.0.9
pyOpenSSL>=21.0.0
# See requirements.txt for full list
```

## 🔒 Security Notes

- Self-signed certificates for development only
- Use proper SSL certificates in production
- Never commit secrets to version control
- Session data stored securely

## 🚀 Deployment

### Production Considerations

1. **Use proper SSL certificates** (not self-signed)
2. **Use production WSGI server** (Gunicorn, uWSGI)
3. **Set strong SECRET_KEY**
4. **Use professional translation API** (Google Cloud Translation)
5. **Add rate limiting** for API endpoints
6. **Implement user authentication** if needed

## 📚 Documentation

- [Multilingual Guide](MULTILINGUAL_GUIDE.md) - Complete multilingual documentation
- [Quick Start Guide](MULTILINGUAL_QUICKSTART.md) - User-friendly quick start
- API documentation (coming soon)

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- Add more job roles and questions
- Improve translation quality
- Add more languages
- Enhance AI feedback algorithms
- Add authentication system
- Improve UI/UX

## 📄 License

See LICENSE file for details.

## 🙏 Acknowledgments

- NLTK for natural language processing
- Google Translate for translation services
- Web Speech API for voice features
- Flask community for excellent documentation

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check the troubleshooting guide
- Read the multilingual documentation

---

**Made with ❤️ for better interview preparation**

**Multilingual support added January 2026** 🌍