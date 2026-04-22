import streamlit as st
from extractor import escape_latex,get_final_clean_text as clean_pdf_text
from schema import CVData
from langchain.chat_models import ChatOpenAI
from langchain.output_parsers import PydanticOutputParser
from langchain.output_parsers import PydanticOutputParser, OutputFixingParser
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os 

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("Please set the OPENROUTER_API_KEY environment variable.")


st.set_page_config(page_title="AnonCV AI", page_icon="🛡️")
st.title("🛡️ AI CV Anonymizer")

if not api_key:
    st.error("🔑 API Key not found! Please check your .env file for OPENROUTER_API_KEY.")
    st.stop()

model_name = st.sidebar.selectbox(
    "Select Model", 
    ["openai/gpt-oss-120b:free", "mistralai/mistral-7b-instruct:free", "google/gemini-pro-1.5"]
)

uploaded_file = st.file_uploader("Upload CV (PDF)", type="pdf")

if uploaded_file:
    parser = PydanticOutputParser(pydantic_object=CVData)
    llm = ChatOpenAI(
            model=model_name,
            openai_api_key=api_key,
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=0,
            model_kwargs={"response_format": {"type": "json_object"}} 
        )

    fixing_parser = OutputFixingParser.from_llm(parser=parser, llm=llm)

    format_instructions = parser.get_format_instructions()

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are a highly technical CV parser. "
            "Your output must be VALID JSON ONLY. Do not include any intro, summary, or conversational text. "
            "If a field is unknown, use an empty list or null. \n\n"
            "{format_instructions}"
        )),
        ("user", "Extract and anonymize this CV: \n\n {cv_text}")
    ])

    # 4. Use JSON Mode in the LLM config
   
    # 5. The Chain
    chain = prompt | llm | fixing_parser

    if st.button("Process & Anonymize"):
        with st.spinner("Analyzing 'weird' formatting..."):
            try:
                raw_text = clean_pdf_text(uploaded_file)
                cv_object = chain.invoke({"cv_text": raw_text,"format_instructions": format_instructions})
                
                # --- LaTeX Generation ---
                latex_code = r"\documentclass{article}" + "\n"
                latex_code += r"\usepackage[utf8]{inputenc}" + "\n"
                latex_code += r"\begin{document}" + "\n"
                
                latex_code += r"\section*{Formation}" + "\n"
                latex_code += r"\begin{itemize}" + "\n"
                for f in cv_object.formation:
                    latex_code += f"  \\item \\textbf{{{escape_latex(f.degree)}}}, {escape_latex(f.institution)} ({escape_latex(f.date)})\n"
                latex_code += r"\end{itemize}" + "\n"
                
                latex_code += r"\section*{Experience}" + "\n"
                for e in cv_object.experience:
                    latex_code += f"\\noindent \\textbf{{{escape_latex(e.role)}}} $|$ {escape_latex(e.company)} \\\\" + "\n"
                    latex_code += r"\begin{itemize}" + "\n"
                    for t in e.tasks:
                        latex_code += f"  \\item {escape_latex(t)}\n"
                    latex_code += r"\end{itemize}" + "\n"
                
                latex_code += r"\section*{Skills}" + "\n"
                latex_code += escape_latex(", ".join(cv_object.skills)) + "\n"
                latex_code += r"\end{document}"
                
                st.subheader("LaTeX Preview")
                st.code(latex_code, language="latex")
                st.download_button("Download .tex", latex_code, "cv_anonymized.tex")
            
            except Exception as e:
                st.error(f"Something went wrong: {e}")