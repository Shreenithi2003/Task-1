# modules/summarizer.py
import os
import yaml
import pdfplumber  # pip install pdfplumber
from google import genai

# --------------------------
# Load Gemini API key
# --------------------------
with open("config/settings.yaml", "r") as f:
    config = yaml.safe_load(f)

GEMINI_API_KEY = config["gemini"]["api_key"]

# --------------------------
# Create a Gemini client
# --------------------------
client = genai.Client(api_key=GEMINI_API_KEY)

# --------------------------
# Model name
# --------------------------
GEMINI_MODEL = "gemini-2.5-flash"

# --------------------------
# Extract text from PDF
# --------------------------
def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"[WARNING] Failed to read PDF {pdf_path}: {e}")
    return text.strip()

# --------------------------
# Generate summary using Gemini (new API)
# --------------------------
def generate_summary(text, max_input_length=4000):
    chunks = [text[i:i + max_input_length] for i in range(0, len(text), max_input_length)]
    summaries = []

    for idx, chunk in enumerate(chunks, start=1):
        try:
            prompt = f"""
Summarize the following text into a structured business report:
1. Executive Summary
2. Key Insights
3. Risks & Challenges
4. Recommendations

Text:
{chunk}
"""
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config={
                    "temperature": 0.3,
                    "max_output_tokens": 1000,
                    "top_p": 0.95,
                    "top_k": 40
                }
            )
            # Ensure only string is appended
            summaries.append(response.text or "")
        except Exception as e:
            print(f"⚠️ Error summarizing chunk {idx}: {e}")
            summaries.append("")  # Append empty string to avoid None

    return "\n\n".join(summaries)


# --------------------------
# Process PDFs in a folder and save summaries
# --------------------------
def process_pdf_folder(input_dir="modules/input_files", output_dir="outputs"):
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if not filename.lower().endswith(".pdf"):
            continue

        pdf_path = os.path.join(input_dir, filename)
        print(f"\nProcessing PDF: {filename}")

        text = extract_text_from_pdf(pdf_path)
        if not text:
            print(f"No text found in {filename}, skipping.")
            continue

        summary_text = generate_summary(text)

        output_filename = filename.replace(".pdf", "_summary.txt")
        output_path = os.path.join(output_dir, output_filename)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(summary_text)

        print(f"✅ Summary saved to: {output_path}")

# --------------------------
# Standalone run
# --------------------------
if __name__ == "__main__":
    process_pdf_folder()
