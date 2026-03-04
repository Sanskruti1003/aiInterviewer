# Multilingual Interview Support

## Overview
The AI Hiring platform now fully supports conducting interviews in multiple languages. Users can select their preferred language and the system will:

1. **Translate interview questions** to the selected language
2. **Speak questions** using Text-to-Speech (TTS) in the selected language
3. **Recognize voice answers** using Speech-to-Text in the selected language
4. **Translate feedback** to the selected language
5. **Localize the UI** to the selected language

## Supported Languages

- 🇺🇸 English (en)
- 🇪🇸 Spanish (es)
- 🇫🇷 French (fr)
- 🇩🇪 German (de)
- 🇮🇳 Hindi (hi)
- 🇨🇳 Chinese (zh-cn)
- 🇯🇵 Japanese (ja)
- 🇸🇦 Arabic (ar)
- 🇵🇹 Portuguese (pt)
- 🇷🇺 Russian (ru)

## How It Works

### 1. Language Selection
Users can select their preferred language from the dropdown in the navigation bar. The selection is stored in the session and persists throughout the interview.

### 2. Question Translation
When an interview starts, questions are automatically translated to the selected language:

```python
# In app.py
if lang != 'en':
    questions = multilingual_support.translate_questions(questions, lang)
```

### 3. Text-to-Speech (TTS)
The AI interviewer speaks questions in the selected language using browser-based TTS:

```javascript
// Language-aware TTS
const textToSpeech = new TextToSpeech(currentLanguage);
textToSpeech.speakQuestion("Your translated question here");
```

**Supported Voice Languages:**
- Maps language codes to browser voice locales
- Automatically selects appropriate voice for each language
- Fallback to English if language not available

### 4. Speech-to-Text (Voice Recognition)
Voice recognition automatically uses the selected language:

```javascript
// Language-aware voice recognition
voiceRecognition.setLanguage('es'); // for Spanish
```

**Browser Support:**
- Chrome: Full support for all languages
- Edge: Full support for all languages
- Firefox: Limited voice support
- Safari: Varies by language

### 5. Feedback Translation
AI feedback is automatically translated to the user's language:

```python
# In app.py
if lang != 'en':
    ai_feedback = multilingual_support.translate_feedback(ai_feedback, lang)
```

## Usage Instructions

### For Users

1. **Select Language:**
   - Navigate to the home page
   - Click the language dropdown in the top navigation bar
   - Select your preferred language

2. **Start Interview:**
   - Upload your resume (optional)
   - Select job role
   - Click "Start Video Interview"

3. **During Interview:**
   - Questions will be displayed and spoken in your selected language
   - Use voice input to answer in your language
   - Or type your answers in your language
   - Feedback will be provided in your language

### For Developers

#### Adding a New Language

1. **Update `utils/translator.py`:**
```python
SUPPORTED_LANGUAGES = {
    'en': 'English',
    'new_lang': 'New Language Name',
    # ... other languages
}
```

2. **Add UI translations:**
```python
def get_ui_translations(self, lang='en'):
    translations = {
        'new_lang': {
            'home': 'Translated Home',
            'start_interview': 'Translated Start Interview',
            # ... other UI strings
        }
    }
```

3. **Test voice support:**
- Verify TTS works in browser
- Test voice recognition accuracy
- Check translation quality

#### Translation Service

The system uses Google Translate API via the `googletrans` library:

```python
from googletrans import Translator

translator = Translator()
result = translator.translate(text, dest='es', src='en')
```

**Note:** For production use, consider using Google Cloud Translation API for better reliability and quota management.

## Technical Details

### Language Code Mapping

| Code | Language | TTS Locale | STT Locale |
|------|----------|------------|------------|
| en | English | en-US | en-US |
| es | Spanish | es-ES | es-ES |
| fr | French | fr-FR | fr-FR |
| de | German | de-DE | de-DE |
| hi | Hindi | hi-IN | hi-IN |
| zh-cn | Chinese | zh-CN | zh-CN |
| ja | Japanese | ja-JP | ja-JP |
| ar | Arabic | ar-SA | ar-SA |
| pt | Portuguese | pt-PT | pt-PT |
| ru | Russian | ru-RU | ru-RU |

### Session Management

Language preference is stored in Flask session:
```python
session['language'] = lang  # Preserved throughout interview
```

### API Endpoints

- **`/set_language/<lang>`** - Set user's preferred language
- **`/translate_text`** - Translate text between languages (POST)

## Limitations & Considerations

### 1. Translation Quality
- Automatic translations may not be perfect
- Technical terminology might not translate accurately
- Consider having native speakers review translations

### 2. Voice Recognition Accuracy
- Accuracy varies by language and accent
- Background noise can affect recognition
- Users can always type answers as fallback

### 3. Browser Compatibility
- TTS quality varies by browser and OS
- Not all languages have high-quality voices
- Mobile browsers may have limited support

### 4. Performance
- Real-time translation adds latency
- Consider caching common translations
- TTS requires browser audio support

## Testing

### Manual Testing Checklist

- [ ] Language selector works on all pages
- [ ] Questions are translated correctly
- [ ] TTS speaks in correct language
- [ ] Voice recognition understands the language
- [ ] Feedback is translated
- [ ] UI text is localized
- [ ] Session persists language choice
- [ ] Results page shows translated content

### Automated Testing

```python
# Test language translation
def test_translate_questions():
    support = MultilingualSupport()
    questions = [{'question': 'What is your experience?', 'type': 'technical'}]
    translated = support.translate_questions(questions, 'es')
    assert 'experiencia' in translated[0]['question'].lower()
```

## Future Enhancements

1. **Offline Translation Support**
   - Cache common phrases
   - Use local translation models

2. **Accent Detection**
   - Adjust voice recognition sensitivity
   - Provide accent options

3. **Mixed Language Support**
   - Allow technical terms in English
   - Support code-switching

4. **Professional Translation**
   - Use human translators for key content
   - Implement translation review workflow

5. **Language-Specific Question Banks**
   - Culturally appropriate questions
   - Region-specific interview practices

## Troubleshooting

### Issue: TTS Not Speaking
**Solution:** 
- Check browser support for Web Speech API
- Ensure audio permissions are granted
- Try a different browser (Chrome recommended)

### Issue: Voice Recognition Not Working
**Solution:**
- Verify microphone permissions
- Check HTTPS connection (required for microphone)
- Ensure selected language is supported by browser

### Issue: Poor Translation Quality
**Solution:**
- Use simpler sentence structures
- Avoid idioms and colloquialisms
- Consider manual translation for critical content

### Issue: Wrong Language Voice
**Solution:**
- Browser may not have voice for that language
- Install language pack for OS
- Fallback to text-only mode

## Resources

- [Web Speech API Documentation](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)
- [Google Translate API](https://cloud.google.com/translate/docs)
- [Browser Compatibility](https://caniuse.com/speech-recognition)

## Contact & Support

For questions or issues with multilingual support:
- Open an issue on GitHub
- Contact the development team
- Check the FAQ section

---

**Last Updated:** January 2026
**Version:** 1.0
