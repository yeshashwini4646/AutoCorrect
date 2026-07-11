
# ✍️ AutoCorrect

A Python application that provides real-time spelling autocorrection, word prediction, and speech-based input.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

---

## 📖 About

AutoCorrect combines spelling correction, word prediction, and speech input into a single application, using a frequency-based dictionary to suggest and correct words as you type or speak.

## ✨ Features

- ✅ **Spelling Autocorrection** — corrects misspelled words using a frequency dictionary
- 🔮 **Word Prediction** — suggests likely next words
- 🎙️ **Speech Input** — supports voice-based interaction
- 🖥️ **Simple App Interface** — run directly via `app.py`
- 🪟 **One-click launch on Windows** — via `run_app.bat`

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python |
| **Spelling Correction** | Frequency dictionary-based lookup (SymSpell-style dictionary) |
| **Speech** | Speech recognition module |

## 📂 Project Structure

```
AutoCorrect/
├── app.py                              # Main application entry point
├── autocorrect_module.py               # Spelling correction logic
├── prediction_module.py                # Word prediction logic
├── speech_module.py                    # Speech input handling
├── frequency_dictionary_en_82_765.txt  # English word frequency dictionary
├── requirement.txt                     # Python dependencies
└── run_app.bat                         # Windows launch script
```

## 🚀 Getting Started

### Prerequisites
- [Python 3.9+](https://www.python.org/)

### Setup

```bash
# Clone the repository
git clone https://github.com/yeshashwini4646/AutoCorrect.git
cd AutoCorrect

# Install dependencies
pip install -r requirement.txt

# Run the application
python app.py
```

**Windows users** can also double-click `run_app.bat` to launch the app directly.

## 🔮 Future Improvements

- Support for additional languages
- Grammar correction alongside spelling correction
- Web-based interface for broader accessibility

## 👩‍💻 Author

**Yeshashwini N**
[GitHub](https://github.com/yeshashwini4646) · [LinkedIn](https://www.linkedin.com/in/yeshashwini-n-414186308)

---

⭐ If you found this project useful, consider giving it a star!
