# ✨ AutoCorrectAI

An AI-powered grammar correction and text enhancement tool built using Flask and a fine-tuned T5 Transformer model. AutoCorrectAI improves grammar, spelling, punctuation, sentence flow, and clarity through a modern interactive web interface — all running locally on your machine.

---

# 🚀 Features

- 🧠 AI-powered grammar correction using T5 Transformer
- ✍️ Improves sentence structure and fluency
- 🔤 Fixes spelling, punctuation, and capitalization
- ⚡ Real-time character counter
- 📋 One-click copy corrected text
- 🔄 Instant clear/reset functionality
- 🎨 Modern responsive UI with premium design
- 🌐 Multiple writing modes (Grammar, Clarity, Formal, Concise)
- 🔒 100% local processing via Flask backend
- 🤖 Beam-search text generation for smarter corrections
- 📱 Fully responsive for desktop and mobile

---

# 🧠 Tech Stack

## 🔹 Backend
- 🐍 Python
- 🌐 Flask
- 🤗 Transformers (HuggingFace)
- 🔥 PyTorch
- 🧠 T5 Transformer Model

## 🔹 Frontend
- 🧾 HTML5
- 🎨 CSS3
- ⚙️ JavaScript

### Frontend Features
- Live character counter
- Copy-to-clipboard
- Dynamic UI interactions
- Loading animation
- Responsive layout
- Typewriter effect output

---

# 📂 Project Structure

```bash
AutoCorrectAI/

├── app.py
├── ai_model.py
├── train.py
├── requirements.txt

├── my_model/
│   ├── config.json
│   ├── tokenizer.json
│   ├── pytorch_model.bin
│   └── ...

├── templates/
│   └── index.html

├── static/
│   └── style.css

├── checkpoints/
│   └── checkpoint-xxx/

└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/AshutoshNayak957/AutoCorrectAI.git

cd AutoCorrectAI
```

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 3️⃣ Run Application

```bash
python app.py
```

## 4️⃣ Open in Browser

```bash
http://127.0.0.1:5000
```

---

# 🧪 Example

## 📝 Input

```text
she dont know how to write properly
```

## ✅ Output

```text
She doesn't know how to write properly.
```

---

# ⚙️ How It Works

1. User enters text in the web interface
2. JavaScript handles UI interactions
3. Flask sends text to the backend
4. T5 model processes input using:

```python
grammar: your_text_here
```

5. AI generates corrected output
6. Result appears instantly in the UI

---

# 🎯 UI Highlights

- ✨ Premium modern interface
- 🎨 Smooth animations and transitions
- 📊 Live character tracking
- ⚡ Fast correction workflow
- 📋 One-click copy output
- 🌈 Responsive split editor layout
- 🔄 Interactive correction modes

---

# 🧠 AI Model Details

The project uses a Transformer-based T5 model trained for grammar correction tasks.

## Generation Settings

```python
outputs = model.generate(
    input_ids,
    max_length=256,
    num_beams=6,
    no_repeat_ngram_size=2,
    repetition_penalty=1.5,
    early_stopping=True
)
```

These settings help:
- reduce repetitive outputs
- improve sentence fluency
- generate more natural corrections

---

# ⚠️ Notes

- ⏳ First startup may take time while loading the model
- 💾 Model checkpoints are saved automatically during training
- 🔒 Works fully offline after setup
- 📦 Large models may use significant RAM/CPU during inference
- 🖥️ GPU is optional but improves training speed

---

# 🔮 Future Improvements

- 🟡 Real-time grammar underline
- 📊 Writing quality score
- 🔍 Mistake highlighting with explanations
- 🌐 Cloud deployment
- 🧩 Browser extension
- 🗣️ Voice-to-text correction
- 📑 PDF & DOCX support

---

# 👨‍💻 Author

**Ashutosh Nayak**  
B.Tech — C. V. Raman Global University

---

# ⭐ Support

If you liked this project:

- ⭐ Star the repository
- 🚀 Share it with others
- 💡 Use it in your own projects

---

# 📜 License

This project is open-source and available under the MIT License.