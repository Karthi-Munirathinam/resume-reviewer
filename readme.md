# Resume Reviewer AI 📄🤖

An intelligent resume analysis tool powered by OpenAI's GPT-4 and LangChain that provides detailed feedback on resumes, including strengths, weaknesses, and actionable recommendations for improvement.

## 🌟 Features

- **AI-Powered Analysis**: Uses OpenAI's GPT-4o-mini model for intelligent resume evaluation
- **PDF Processing**: Automatically extracts text from PDF resumes
- **Structured Output**: Returns analysis in a well-structured JSON format using Pydantic models
- **Comprehensive Review**: Provides:
  - Candidate name extraction
  - Detailed strengths analysis
  - Areas for improvement (weaknesses)
  - Actionable recommendations

## 🏗️ Architecture

The project follows a clean, modular architecture:

```
resume_reviewer/
├── main.py           # Main application logic and chain building
├── models.py         # Pydantic models for structured output
├── utils.py          # Utility functions for PDF processing
├── requirement.txt   # Project dependencies
├── resume.pdf        # Sample resume file
└── README.md         # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- OpenAI API Key

### Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd resume_reviewer
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirement.txt
   ```

3. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

### Usage

#### Basic Usage

```python
from main import review_resume

# Analyze a resume
result = review_resume("path/to/your/resume.pdf")

if result:
    print(f"Candidate: {result.name}")
    print(f"Strengths: {result.strengths}")
    print(f"Weaknesses: {result.weaknesses}")
    print(f"Recommendations: {result.recommendations}")
```

#### Command Line Usage

```bash
python main.py
```

This will analyze the default `resume.pdf` file in the project directory.

## 📋 Dependencies

- **langchain-openai**: OpenAI integration for LangChain
- **langchain-core**: Core LangChain functionality
- **pydantic**: Data validation and parsing
- **PyPDF2**: PDF text extraction
- **python-dotenv**: Environment variable management

## 🔧 Core Components

### 1. ResumeReview Model (`models.py`)

A Pydantic model that ensures structured output:

```python
class ResumeReview(BaseModel):
    name: str = Field(..., description="The name of the candidate")
    strengths: List[str] = Field(..., description="The strengths of the candidate")
    weaknesses: List[str] = Field(..., description="The weaknesses of the candidate")
    recommendations: List[str] = Field(..., description="The recommendations for the candidate")
```

### 2. PDF Processing (`utils.py`)

Extracts text content from PDF files:

```python
def extract_text_from_pdf(pdf_path: str) -> str:
    # Extracts and returns all text content from PDF
```

### 3. AI Chain (`main.py`)

Creates a LangChain pipeline with:

- **System Prompt**: Defines the AI's role as an expert resume reviewer
- **Human Prompt**: Provides the resume text and formatting instructions
- **LLM**: Uses GPT-4o-mini with deterministic output (temperature=0)
- **Parser**: Ensures output conforms to the ResumeReview model

## 🎯 How It Works

1. **PDF Text Extraction**: The system extracts text from the uploaded PDF resume
2. **AI Analysis**: The text is sent to OpenAI's GPT-4o-mini model with specific prompts
3. **Structured Parsing**: The AI response is parsed into a structured format using Pydantic
4. **Output Generation**: Returns a comprehensive analysis with name, strengths, weaknesses, and recommendations

## 📊 Sample Output

```json
{
  "name": "John Doe",
  "strengths": [
    "Strong technical skills in Python and machine learning",
    "Excellent project management experience",
    "Good educational background in Computer Science"
  ],
  "weaknesses": [
    "Limited cloud computing experience",
    "No mention of soft skills",
    "Lacks industry certifications"
  ],
  "recommendations": [
    "Add cloud platform certifications (AWS, Azure, GCP)",
    "Include examples of teamwork and leadership",
    "Quantify achievements with specific metrics",
    "Add a professional summary section"
  ]
}
```

## ⚙️ Configuration

The application uses the following configuration:

- **Model**: GPT-4o-mini (cost-effective and efficient)
- **Temperature**: 0 (deterministic output)
- **Output Format**: Structured JSON via Pydantic parsing

## 🛡️ Error Handling

The application includes robust error handling for:

- Missing OpenAI API key
- PDF reading errors
- AI model response parsing
- File not found scenarios

## 🔮 Future Enhancements

- [ ] Support for multiple file formats (DOC, DOCX, TXT)
- [ ] Web interface for easy resume upload
- [ ] Batch processing for multiple resumes
- [ ] Integration with ATS systems
- [ ] Resume scoring system
- [ ] Export analysis to different formats (PDF, Word)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the AI framework
- [OpenAI](https://openai.com/) for the GPT models
- [Pydantic](https://pydantic-docs.helpmanual.io/) for data validation

## 📞 Support

If you encounter any issues or have questions, please [open an issue](https://github.com/karthi-munirathinam/resume_reviewer/issues) on GitHub.

---

**Made with ❤️ and AI** - Transform your resume review process with the power of artificial intelligence!
