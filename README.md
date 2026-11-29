# AI Resume Analyzer & Job Recommendation System

An NLP-powered web application built with **Python** and **Streamlit** that analyzes student resumes (PDF/DOCX), extracts technical skills, calculates job-role match scores using **TF-IDF & Cosine Similarity**, identifies skill gaps, and generates a personalized weekly learning roadmap with a downloadable PDF report.

---

## Features

- **Multi-Format Resume Parsing:** Extracts and cleans text from both `.pdf` and `.docx` files in memory without storing personal data.
- **Automated Skill Extraction:** Detects 30+ technical skills (including special tokens like `C++`, `C#`, and `.NET`) and groups them by category.
- **Role Matching & Ranking:** Evaluates resumes against target roles (*Data Analyst, Machine Learning Engineer, AI Engineer, NLP Engineer, Computer Vision Engineer*) using a weighted combination of **Skill Overlap (70%)** and **TF-IDF Cosine Similarity (30%)**.
- **Skill-Gap Analysis & Learning Roadmap:** Pinpoints missing skills for any selected role and generates a structured weekly learning plan.
- **Interactive Dashboard & PDF Export:** Displays interactive Plotly charts and exports a formatted `.pdf` analysis report.
- **Responsible AI Design:** Ignores demographic attributes (age, gender, nationality, photo) and treats match scores strictly as educational guidance.

---

## System Architecture & Workflow

```mermaid
flowchart TD
    A[Upload Resume: PDF / DOCX] --> B[Text Extraction: pypdf / python-docx]
    B --> C[Text Cleaning & Normalization]
    C --> D[Skill Extraction via Controlled Dictionary]
    C --> E[TF-IDF Vectorization]
    D --> F[Skill-Gap & Overlap Analysis]
    E --> G[Cosine Similarity Scoring]
    F --> H[Weighted Match Score & Role Ranking]
    G --> H
    H --> I[Streamlit Dashboard & Plotly Charts]
    F --> J[Weekly Learning Roadmap]
    I --> K[Downloadable PDF Analysis Report]
    J --> K
```

---

## Project Structure

```text
ai_resume_analyzer/
├── app.py                     # Main Streamlit dashboard & PDF report generator
├── resume_parser.py           # PDF and DOCX text extraction
├── text_cleaner.py            # Text normalization preserving C++, C#, .NET
├── skill_extractor.py         # Regex-based skill detection & categorization
├── job_matcher.py             # TF-IDF cosine similarity & role ranking
├── roadmap_generator.py       # Rule-based weekly learning roadmap
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .gitignore                 # Ignored system/environment files
├── data/
│   ├── job_roles.csv          # Target job roles, descriptions & required skills
│   └── skill_dictionary.csv   # Controlled skill list, categories & roadmap tips
├── sample_resumes/            # Anonymized sample resumes for testing
├── reports/                   # Sample exported PDF analysis reports
└── tests/
    └── test_cases.csv         # Evaluation and testing log
```

---

## Setup & Installation (macOS / Linux / Windows)

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd ai-resume-analyzer
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

---

## Usage Instructions

1. Open the local URL shown in the terminal (typically `http://localhost:8501`).
2. Upload an anonymized resume in **PDF** or **DOCX** format (max 5 MB).
3. Review your **Top 3 Recommended Job Roles** and the interactive **Match Score Bar Chart**.
4. Select a **Target Role** from the dropdown to inspect **Skills Found**, **Missing Skills**, and your **Suggested Learning Roadmap**.
5. Click **Download Analysis Report (PDF)** to save your evaluation.

---

## Responsible AI & Privacy Disclaimer

- **Guidance Only:** Match scores are educational estimates based on keyword overlap and text similarity—not automated hiring or rejection decisions.
- **Bias Prevention:** Personal and demographic attributes (name, gender, age, religion, nationality, photograph) are excluded from scoring.
- **Data Privacy:** Uploaded resumes are processed strictly in memory and are never saved permanently on the server.
-