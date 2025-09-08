import re
import os
import streamlit as st
from symspellpy import SymSpell, Verbosity
import language_tool_python
import speech_recognition as sr
import pyttsx3

# ---------- Load SymSpell (conservative) ----------
@st.cache_resource
def load_symspell():
    sym = SymSpell(max_dictionary_edit_distance=1, prefix_length=7)
    base = os.path.dirname(__file__)
    dict_path = os.path.join(base, "frequency_dictionary_en_82_765.txt")
    bigram_path = os.path.join(base, "frequency_bigramdictionary_en_243_342.txt")

    if not os.path.exists(dict_path):
        st.error("Missing frequency_dictionary_en_82_765.txt in project folder.")
    else:
        sym.load_dictionary(dict_path, term_index=0, count_index=1)

    if os.path.exists(bigram_path):
        sym.load_bigram_dictionary(bigram_path, term_index=0, count_index=2)

    # Add domain-specific and proper names to preserve
    custom_terms = [
        "assignment", "assignments", "AI", "Streamlit",
        "Yashu", "OpenAI", "Python", "SymSpell"
    ]
    for term in custom_terms:
        sym.create_dictionary_entry(term.lower(), 1)

    return sym

sym_spell = load_symspell()

# ---------- Load grammar tool once ----------
@st.cache_resource
def load_tool():
    return language_tool_python.LanguageTool('en-US')

tool = load_tool()

# ---------- Helpers ----------
WORD_RE = re.compile(r"[A-Za-z']+|[\d]+|[^\w\s]|\s+")

def _preserve_case(src: str, dst: str) -> str:
    if src.isupper():
        return dst.upper()
    if src.istitle():
        return dst.capitalize()
    return dst

def correct_spelling(text: str) -> str:
    tokens = WORD_RE.findall(text)
    out = []
    for t in tokens:
        if not t.isalpha() or len(t) == 1:
            out.append(t)
            continue
        suggestions = sym_spell.lookup(t.lower(), Verbosity.CLOSEST, max_edit_distance=1)
        if suggestions:
            cand = suggestions[0].term
            out.append(_preserve_case(t, cand))
        else:
            out.append(t)
    return "".join(out)

def correct_grammar(text: str) -> str:
    matches = tool.check(text)
    return language_tool_python.utils.correct(text, matches)

def speak_text(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# ---------- Streamlit App ----------
st.title("📝 Autocorrect App (Spelling + Grammar + TTS + Speech Recognition)")

# Input area
user_input = st.text_area("Enter text to autocorrect", height=150)

# ----------- Speech Recognition ----------
if st.button("🎤 Dictate Text"):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... Please speak clearly")
        audio = recognizer.listen(source)
        try:
            speech_text = recognizer.recognize_google(audio)
            user_input += " " + speech_text
            st.success("🎙️ Speech recognized!")
        except sr.UnknownValueError:
            st.error("Could not understand audio.")
        except sr.RequestError:
            st.error("Could not request results; check your internet connection.")

# ----------- Autocorrect + TTS ----------
if st.button("Autocorrect & Read Aloud"):
    if user_input.strip():
        with st.spinner("Correcting your text..."):
            # Step 1: Spelling correction (with proper names preserved)
            step1 = correct_spelling(user_input)
            # Step 2: Grammar correction
            corrected = correct_grammar(step1)
        st.success("✅ Corrected Text:")
        st.write(corrected)

        # Read aloud corrected text
        speak_text(corrected)

        # Option to download corrected text
        st.download_button(
            label="💾 Download Corrected Text",
            data=corrected,
            file_name="corrected_text.txt",
            mime="text/plain"
        )
    else:
        st.warning("⚠️ Please enter some text first.")
