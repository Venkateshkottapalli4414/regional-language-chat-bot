from flask import Flask, request, jsonify, render_template
from transformers import BertForSequenceClassification, BertTokenizerFast, pipeline
import torch
import json
import random
import os
from flask_cors import CORS

app = Flask(__name__, static_folder='', template_folder='')
CORS(app)

model_path = "C:/Users/91995/OneDrive/Desktop/ml/savedm"
intents_path = "C:/Users/91995/OneDrive/Desktop/ml/intentsFORGVPcollege mod.json"

if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model path not found: {model_path}")

if not os.path.exists(intents_path):
    raise FileNotFoundError(f"Intents path not found: {intents_path}")

tokenizer = BertTokenizerFast.from_pretrained(model_path)
model = BertForSequenceClassification.from_pretrained(model_path)
chatbot = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)

def load_json_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        file = json.load(f)
    return file

intents = load_json_file(intents_path)
labels = [intent['tag'].strip() for intent in intents['intents']]
label2id = {label: i for i, label in enumerate(labels)}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat_endpoint():
    data = request.get_json()
    user_input = data['message']
    try:
        result = chatbot(user_input)[0]
        score = result['score']
        label = result['label']

        if score < 0.8:
            response = "Sorry, I can't answer that."
        else:
            label_id = label2id[label]
            response = random.choice(intents['intents'][label_id]['responses'])
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': f"An error occurred: {e}"})

if __name__ == '__main__':
    app.run(debug=True)