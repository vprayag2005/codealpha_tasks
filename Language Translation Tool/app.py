import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import os

st.set_page_config(page_title="Language Translation Tool", page_icon="🌍", layout="centered")

st.title("🌍 Language Translation Tool")
st.markdown("Translate text between multiple languages and listen to the pronunciation!")

# Retrieve supported languages from deep-translator
@st.cache_data
def get_languages():
    try:
        langs = GoogleTranslator().get_supported_languages(as_dict=True)
        return langs
    except Exception as e:
        st.error(f"Failed to fetch languages: {e}")
        return {'english': 'en', 'spanish': 'es', 'french': 'fr', 'german': 'de'}

languages_dict = get_languages()
language_names = list(languages_dict.keys())
language_names_capitalized = [name.capitalize() for name in language_names]

st.markdown("### 1. Select Languages")
col1, col2 = st.columns(2)

with col1:
    source_lang_name = st.selectbox("Source Language", ["Auto Detect"] + language_names_capitalized, index=0)
    
with col2:
    default_target_idx = language_names_capitalized.index("Spanish") if "Spanish" in language_names_capitalized else 0
    target_lang_name = st.selectbox("Target Language", language_names_capitalized, index=default_target_idx)

st.markdown("### 2. Enter Text")
source_text = st.text_area("Type or paste your text here:", height=150, placeholder="Hello, how are you?")

st.markdown("### 3. Translate")
if st.button("Translate 🚀", type="primary", use_container_width=True):
    if source_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        with st.spinner("Translating..."):
            try:
                # Resolve language codes
                source_lang_code = 'auto' if source_lang_name == "Auto Detect" else languages_dict[source_lang_name.lower()]
                target_lang_code = languages_dict[target_lang_name.lower()]
                
                # Perform translation
                translator = GoogleTranslator(source=source_lang_code, target=target_lang_code)
                translated_text = translator.translate(source_text)
                
                st.success("Translation Complete!")
                
                # Display Translated text
                st.markdown("#### Translated Text:")
                st.info(translated_text)
                
                # Provide a code block for easy copying (Streamlit handles copy-to-clipboard for code blocks)
                with st.expander("Show copy-friendly version"):
                    st.code(translated_text, language=None)
                
                st.markdown("---")
                
                # Text-to-Speech Feature
                st.markdown("#### 🎧 Listen to Translation")
                with st.spinner("Generating audio..."):
                    try:
                        tts = gTTS(text=translated_text, lang=target_lang_code, slow=False)
                        
                        # Save to temp file
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                            temp_path = fp.name
                            tts.save(temp_path)
                            
                        # Play audio in Streamlit
                        with open(temp_path, "rb") as audio_file:
                            audio_bytes = audio_file.read()
                            st.audio(audio_bytes, format="audio/mp3")
                            
                        # Clean up temp file
                        try:
                            os.remove(temp_path)
                        except Exception:
                            pass
                    except Exception as e:
                        st.warning(f"Audio generation is not supported for this language or failed. ({e})")
                        
            except Exception as e:
                st.error(f"An error occurred during translation: {e}")
