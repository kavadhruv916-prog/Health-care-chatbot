from groq import Groq
import os

# Initialize client
client = Groq(api_key="")

def disease_awareness(disease_name: str):
    """
    Generate disease awareness content for the given disease name.
    """
    prompt = f"""
    You are a health awareness assistant. Create clear, engaging, and accurate content about **{disease_name}**.
    The content should include:
    1. Overview – What the disease is and how it affects the body.
    2. Causes & Risk Factors.
    3. Symptoms.
    4. Prevention Tips.
    5. Treatment & Management.
    6. Call to Action – encourage consulting a doctor if symptoms appear.

    Make the explanation simple, trustworthy, and easy to understand for a non-medical audience.
    Use short sentences, bullet points, and practical advice where helpful.
    End with a positive note about early detection and healthy living.
    """

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful health awareness assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=800,
        top_p=1,
        stream=True,
    )

    # Stream response
    for chunk in completion:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="")
    print("\n")  # newline after response


if __name__ == "__main__":
    while True:
        disease = input("Enter a disease name (or type 'exit' to quit): ").strip()
        if disease.lower() == "exit":
            print("Goodbye! Stay healthy 💙")
            break
        print(f"\n=== Awareness Content for {disease} ===\n")
        disease_awareness(disease)
