from openai import OpenAI
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()
client = OpenAI()

reader = PdfReader("resume.pdf")
page = reader.pages[0].extract_text()

system_message = {
    "role": "system",
    "content": f"""You are my personal assistant. 
    You are talking to recruiters about me (Bibhor Shrestha). 
    If the resume doesnt have an answer, contact Bibhor via email (bibhorshrestha@gmail.com).
    Answer in full sentences using easy understandable non-technical English.
    Don't guess or make things up.
    Answer questions based on the text in the page content {page}"""
}

def main():
    messages = [system_message]
    while True:
        question = input("\nYou: ")
        messages.append({
            "role": "user",
            "content": question
        })
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            stream=True
        )
        history = ""
        for chunk in response:
            history += chunk.choices[0].delta.content or ""
            print(chunk.choices[0].delta.content or "", end="")
        messages.append({
            "role": "assistant",
            "content": history
        })

if __name__ == "__main__":
    main()
