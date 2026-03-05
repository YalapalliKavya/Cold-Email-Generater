# Cold Email Generator

## 📌 Project Overview

Cold Email Generator is an AI-powered application that generates professional cold emails based on job descriptions or company requirements.
The tool helps job seekers create personalized outreach emails quickly using AI.

This project uses **Python**, **Streamlit**, and **Groq LLM** to generate intelligent email content.

---

## 🚀 Features

* Generate professional cold emails instantly
* Input job description or company details
* AI-generated personalized email content
* Simple and interactive user interface
* Fast AI responses using Groq API

---

## 🛠️ Technologies Used

* Python
* Streamlit
* LangChain
* Groq API
* Environment Variables (.env)

---

## 📂 Project Structure

```
cold-email-generator
│
├── app.py              # Main Streamlit application
├── chains.py           # AI prompt and processing logic
├── requirements.txt    # Project dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

1. Clone the repository

```
git clone https://github.com/YalapalliKavya/Cold-Email-Generater.git
```

2. Navigate to the project folder

```
cd Cold-Email-Generater
```

3. Create a virtual environment

```
python -m venv venv
```

4. Activate virtual environment

Windows:

```
venv\Scripts\activate
```

5. Install dependencies

```
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root and add your API key:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```
streamlit run app.py
```

The application will open in your browser.

---

## 📸 Example Use Case

1. Enter a job description.
2. Click **Generate Email**.
3. The AI creates a personalized cold email for job outreach.

---

## 📈 Future Improvements

* Add multiple email templates
* Export emails as PDF
* LinkedIn profile integration
* Email tone customization

---

## 👩‍💻 Author

**Kavya Yalapalli**

---

## ⭐ Support

If you like this project, consider giving it a star on GitHub!
