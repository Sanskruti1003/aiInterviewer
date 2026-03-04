"""
Test script for multilingual features
"""

from utils.translator import MultilingualSupport

def test_translations():
    """Test translation functionality"""
    translator = MultilingualSupport()
    
    print("=" * 60)
    print("Testing AI Interview Assistant - Multilingual Features")
    print("=" * 60)
    
    # Test 1: Display supported languages
    print("\n1. Supported Languages:")
    print("-" * 40)
    for code, name in translator.SUPPORTED_LANGUAGES.items():
        print(f"   {code}: {name}")
    
    # Test 2: Test UI translations
    print("\n2. Testing UI Translations:")
    print("-" * 40)
    test_languages = ['en', 'es', 'fr', 'de', 'hi']
    
    for lang in test_languages:
        translations = translator.get_ui_translations(lang)
        print(f"\n   {translator.SUPPORTED_LANGUAGES[lang]}:")
        print(f"   - Title: {translations['title']}")
        print(f"   - Start Interview: {translations['start_interview']}")
    
    # Test 3: Test text translation
    print("\n3. Testing Text Translation:")
    print("-" * 40)
    test_text = "Welcome to your AI-powered interview. Let's get started!"
    
    print(f"\n   Original (English): {test_text}")
    
    for lang in ['es', 'fr', 'de', 'hi']:
        try:
            translated = translator.translate_text(test_text, lang)
            print(f"   {translator.SUPPORTED_LANGUAGES[lang]}: {translated}")
        except Exception as e:
            print(f"   {translator.SUPPORTED_LANGUAGES[lang]}: Error - {e}")
    
    # Test 4: Test question translation
    print("\n4. Testing Question Translation:")
    print("-" * 40)
    sample_questions = [
        {'question': 'Tell me about yourself', 'type': 'behavioral'},
        {'question': 'What are your technical skills?', 'type': 'technical'}
    ]
    
    print(f"\n   Original Questions:")
    for i, q in enumerate(sample_questions, 1):
        print(f"   {i}. {q['question']}")
    
    try:
        spanish_questions = translator.translate_questions(sample_questions, 'es')
        print(f"\n   Spanish Translation:")
        for i, q in enumerate(spanish_questions, 1):
            print(f"   {i}. {q['question']}")
    except Exception as e:
        print(f"   Error translating questions: {e}")
    
    # Test 5: Test language detection
    print("\n5. Testing Language Detection:")
    print("-" * 40)
    test_texts = {
        'Hello, how are you?': 'en',
        'Hola, ¿cómo estás?': 'es',
        'Bonjour, comment allez-vous?': 'fr',
        'नमस्ते, आप कैसे हैं?': 'hi'
    }
    
    for text, expected in test_texts.items():
        try:
            detected = translator.detect_language(text)
            status = "✓" if detected == expected else "✗"
            print(f"   {status} '{text}' -> Detected: {detected} (Expected: {expected})")
        except Exception as e:
            print(f"   ✗ Error detecting language for '{text}': {e}")
    
    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)

if __name__ == '__main__':
    test_translations()
