from flask import Flask, request, jsonify
import openai

app = Flask(__name__)

# Initialize OpenAI API Key
openai.api_key = 'your-openai-api-key'  # Replace with your actual OpenAI API key

@app.route('/')
def home():
    return "Welcome to the AI Data Analysis Backend!"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    question = data.get('question', '')

    # Process question with OpenAI API
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=f"Answer this data analysis question: {question}",
            max_tokens=150,
            temperature=0.7
        )
        answer = response.choices[0].text.strip()
        return jsonify({"answer": answer})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)