# Blush AI — Document Intelligence Assistant

Blush AI is an AI-powered document assistant that helps users understand PDF documents through natural-language questions and automated summaries.

Built with Python and Flask, the application combines PDF text extraction with Google's Gemini AI to make document exploration faster and more accessible.

## Features

- **PDF Upload:** Upload PDF documents up to 10 MB.
- **Document Question Answering:** Ask questions and receive AI-generated answers based on the uploaded document.
- **AI Summarization:** Generate concise summaries of document content.
- **Document Text Extraction:** Extract readable text from PDF files using PyPDF.
- **Interactive Chat Interface:** Explore document content through a simple chat workspace.
- **Responsive Interface:** Clean interface designed for different screen sizes.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| JavaScript | Frontend functionality |
| HTML5 | Application structure |
| CSS3 | Interface styling |
| Google Gemini API | AI-powered responses and summaries |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |

## Project Structure

```text
blush-ai/
│
├── app.py
├── ai_engine.py
├── document_reader.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/manahiltahir-667/blush-ai.git
```

### 2. Navigate to the project directory

```bash
cd blush-ai
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

Keep your API key private. Never commit your `.env` file to GitHub.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user uploads a PDF document.
2. Flask receives and validates the uploaded file.
3. PyPDF extracts readable text from the document.
4. The extracted content is passed to the Gemini API when the user asks a question or requests a summary.
5. The AI-generated response is displayed in the application.

## Learning Outcomes

This project provided practical experience with:

- Building a Python web application using Flask.
- Integrating an external AI API.
- Extracting and processing PDF content.
- Handling file uploads and validation.
- Connecting frontend interactions with backend endpoints.
- Managing environment variables and API credentials.
- Organizing a multi-file software project.
- Using Git and GitHub for version control.

## Future Improvements

- More efficient document retrieval.
- Chat history and conversational context.
- Page-level references in AI responses.
- Document preview functionality.
- Support for additional document formats.
- Improved error handling and response streaming.

## Screenshots

### Upload Screen

![Blush AI Upload Screen](screenshots/upload-screen.png)

## Author

**Manahil Tahir**

Computer Science Student | Aspiring Software Developer

[GitHub Profile](https://github.com/manahiltahir-667)

---

*Blush AI — Making documents easier to understand.*