from src.ai.gemini import ask_gemini

question = input("Ask Gemini: ")

answer = ask_gemini(question)

print("\nGemini Response:\n")

print(answer)