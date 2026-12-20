# 🎯 AI Placement Mock Interviewer

An AI-powered placement preparation platform that helps students practice technical and HR interviews, receive instant feedback, and improve their interview performance.

## 🚀 Features

- **Resume-Based Interview:** Upload a PDF resume and generate personalized interview questions.
- **Multiple Job Roles:** Python Developer, Machine Learning Engineer, Data Scientist, Web Developer, and AI Engineer.
- **Technical & HR Interviews:** Choose your preferred interview type.
- **AI-Powered Evaluation:** Get scores, strengths, mistakes, suggestions, and sample answers.
- **Performance Analysis:** Receive an overall interview score and detailed feedback.
- **7-Day Improvement Plan:** Get a personalized preparation plan.
- **PDF Report:** Download your interview performance report.
- **Privacy Protection:** Automatically removes email addresses and phone numbers from extracted resume text before AI processing.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- ReportLab
- Regular Expressions

## 📂 Project Structure

```text
AI_Placement_Mock_Interviewer/
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── pages/
│   └── 1_Interview.py
│
├── services/
│   ├── interview_engine.py
│   ├── question_generator.py
│   ├── answer_evaluator.py
│   ├── interview_manager.py
│   └── performance_analyzer.py
│
└── utils/
    ├── privacy.py
    ├── resume_parser.py
    └── pdf_generator.py
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/TejaswiAllam010/AI-Placement-Mock-Interviewer.git
```

### 2. Navigate to the Project Folder

```bash
cd cd AI-Placement-Mock-Interviewer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project directory.

Add:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎤 Application Workflow

1. Enter candidate details.
2. Select a job role and interview type.
3. Upload your resume in PDF format.
4. Generate personalized interview questions.
5. Answer questions one by one.
6. Receive AI-powered feedback.
7. Generate overall performance analysis.
8. Download your interview report.

## 🎯 Project Objective

The objective of this project is to make placement interview preparation more accessible and personalized through Generative AI.

## 👩‍💻 Developer

**Allam Tejaswi**

B.Tech – Artificial Intelligence and Machine Learning

## 🏆 Program

Independently designed and developed an AI-powered placement interview preparation platform using Generative AI.