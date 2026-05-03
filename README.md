\# AI Resume Skill Gap Analyzer



An ML-powered tool that analyzes your resume against job descriptions to identify skill gaps and provide personalized recommendations.



\## Features



\- Upload resume (PDF/DOCX)

\- Compare against job requirements

\- ML-based similarity scoring (TF-IDF + Cosine Similarity)

\- Identify matched and missing skills

\- Get personalized learning recommendations



\## Tech Stack



\- Python

\- Machine Learning (scikit-learn)

\- NLP (TF-IDF, Regex)

\- Streamlit (Web UI)

\- pdfplumber, python-docx (Document parsing)



\## Installation



```bash

git clone https://github.com/yourusername/ai-resume-analyzer.git

cd ai-resume-analyzer

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

```



\## Usage



\### Web Interface

```bash

streamlit run app.py

```



\### Command Line

```bash

python main.py --resume resume.pdf --job job\_description.txt

```



\## Project Structure

ai-resume-analyzer/
├── src/
│   ├── parser.py           # Resume text extraction
│   ├── skill_extractor.py  # NLP skill extraction
│   ├── matcher.py          # ML similarity matching
│   └── analyzer.py         # Main analysis logic
├── data/
│   ├── skills_database.json
│   └── job_descriptions/
├── app.py                  # Streamlit web interface
├── main.py                 # CLI interface
└── requirements.txt

## ML Techniques

- **TF-IDF Vectorization**: Converts skills to numerical vectors
- **Cosine Similarity**: Measures similarity between resume and job description
- **Jaccard Similarity**: Set-based skill matching
- **Fuzzy Matching**: Handles skill variations

## Author

Ashlesh Nayak  
[LinkedIn](https://www.linkedin.com/in/ashlesh-nayak) | [GitHub](https://github.com/ashleshvnayak77-byte)



