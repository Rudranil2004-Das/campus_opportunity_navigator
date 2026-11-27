# 🎓 Campus Opportunity Navigator

An AI-powered placement assistance application built with **Python, Streamlit, and Google Gemini/Groq-compatible AI integration**. It helps college students discover internship opportunities, understand eligibility requirements, estimate stipends, and prepare application drafts through an interactive AI assistant.

## 🚀 Features

- **AI Placement Assistant:** Interact with an AI assistant to explore internships and get placement-related guidance.
- **Student Profile Management:** Provide academic year, skills, email, name, and preferred location.
- **Opportunity Discovery:** Explore available internship listings through an organized catalogue.
- **Eligibility Checking:** Check whether a student meets the minimum academic-year and skill requirements.
- **Stipend Estimation:** Get information about internship stipend ranges.
- **Application Draft Generation:** Prepare and save application drafts for human review.
- **Saved Drafts:** View previously generated application drafts.
- **Interactive Dashboard:** Navigate between the AI Assistant, Opportunity Catalogue, and Saved Drafts.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| Generative AI API | AI-powered placement assistance |
| Pandas | Structured data presentation |
| Python Session State | Chat history management |

## 📂 Project Structure

```text
Campus-Opportunity-Navigator/
│
├── app.py              # Main Streamlit application
├── assistant.py        # AI assistant and opportunity tools
├── data.py             # Internship opportunity dataset
├── .env                # API credentials
├── requirements.txt    # Project dependencies
└── README.md
```
## Live Images

<img width="1911" height="907" alt="image" src="https://github.com/user-attachments/assets/6026f8da-0566-4f16-8147-4145517a1585" />
<img width="1917" height="906" alt="image" src="https://github.com/user-attachments/assets/e37491b2-758f-4928-b75e-7b58bc060efb" />



## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Campus-Opportunity-Navigator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file and add your AI provider's API key.

```env
GEMINI_API_KEY=your_api_key_here
```

Use the environment variable expected by your implementation in `assistant.py`.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 Example Use Cases

Ask the AI assistant questions such as:

- Find internships for Python and SQL.
- Check whether I qualify for INT102.
- Estimate the stipend for INT103.
- Save a draft for INT101.

## 🔐 Privacy & Application Safety

- API credentials should be stored in environment variables.
- The `.env` file should never be committed to GitHub.
- Application drafts are intended for human review.
- The application does not automatically submit internship applications.

## 🎯 Project Objective

The goal of this project is to simplify the internship discovery and application preparation process for college students by combining generative AI with structured opportunity data.

It demonstrates practical implementation of AI-assisted workflows, Python application development, data handling, and interactive dashboard design.

## 👨‍💻 Author

**Rudranil Das**

- GitHub: https://github.com/Rudranil2004-Das
- LinkedIn: https://www.linkedin.com/in/rudranil-das-34783725b
- Portfolio: https://portfolio-jhlp.vercel.app/

---

*Built as a practical AI-powered student placement assistance project.*
