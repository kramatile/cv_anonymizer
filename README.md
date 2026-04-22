# 🛡️ AI-Powered CV Anonymizer & LaTeX Generator

This application automates the process of taking "messily formatted" CVs, anonymizing personal data, and restructuring them into a clean, standardized LaTeX format. 

By leveraging **Large Language Models (LLMs)** and **Pydantic**, the system understands the semantic context of a CV regardless of its layout—effectively solving the issues caused by traditional regex-based parsing.

## ✨ Key Features

* **Semantic Extraction:** Uses LLMs (via OpenRouter) to identify sections like "Experience" or "Formation," even if they use non-standard headers.
* **Guaranteed Structure:** Implements **LangChain** and **Pydantic** to force the LLM to output valid JSON 100% of the time.
* **Deep Anonymization:** Automatically replaces names, phone numbers, and emails with placeholders like `[CANDIDATE]`.
* **LaTeX Export:** Generates ready-to-compile `.tex` code with escaped special characters to prevent compilation errors.
* **PDF to Clean Text:** Uses `PyMuPDF` with block-sorting to maintain reading order from multi-column PDF layouts.

## 🛠️ Tech Stack

* **Frontend:** [Streamlit](https://streamlit.io/)
* **Orchestration:** [LangChain](https://www.langchain.com/)
* **Data Validation:** [Pydantic v2](https://docs.pydantic.dev/)
* **PDF Parsing:** [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/)
* **LLM Gateway:** [OpenRouter](https://openrouter.ai/) (Supports Llama 3, Mistral, Gemini, etc.)

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.9+
* An [OpenRouter API Key](https://openrouter.ai/keys)

### 2. Installation
Clone the repository and install the dependencies:
```bash
git clone [https://github.com/your-username/cv-anonymizer.git](https://github.com/your-username/cv-anonymizer.git)
cd cv-anonymizer
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory and add your API key:
```env
OPENROUTER_API_KEY=your_key_here
```

### 4. Run the App
```bash
streamlit run app.py
```

## 🧠 How it Works

1.  **Extraction:** The PDF is broken into text blocks and sorted vertically to handle sidebars correctly.
2.  **Prompting:** A Pydantic schema is converted into formatting instructions and sent to the LLM along with the text.
3.  **Parsing:** LangChain's `OutputFixingParser` ensures that if the LLM makes a formatting mistake, it is automatically corrected.
4.  **Formatting:** The validated Python object is mapped into a LaTeX template, ensuring all special characters (like `&` or `%`) are safely escaped.

## 📝 License
Distributed under the MIT License.

