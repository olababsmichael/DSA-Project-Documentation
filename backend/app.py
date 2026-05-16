from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the AI Data Analysis Backend!"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    question = data.get('question', '')
    # Process question with AI logic
    return jsonify({"answer": "This is where the AI analysis response will go."})

if __name__ == '__main__':
    app.run(debug=True)