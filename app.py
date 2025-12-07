from flask import Flask, render_template, request, redirect, url_for
from gtts import gTTS
import json
import random
import os

app = Flask(__name__)

with open('questions.json', 'r') as f:
    data = json.load(f)

question_list = data['questions']
current_index = 0
user_answers = []

def generate_audio(text, filename):
    tts = gTTS(text=text, lang='en')
    path = os.path.join('static/audio', filename)
    tts.save(path)
    return path

@app.route('/')
def home():
    global current_index, user_answers
    current_index = 0
    user_answers = []
    return render_template('index.html', stage="video", video='static/tutor_video.mp4')

@app.route('/explanation')
def explanation():
    explanation_text = (
        "Welcome to learning Addition! Addition means putting numbers together. "
        "Imagine you have 2 apples and your friend gives you 3 more apples. Now, you have 2 plus 3 apples. "
        "That's 5 apples! Another example: If you see 4 birds on a tree and 2 more birds join them, how many are there now? "
        "Yes, 6 birds! This is what addition does."
    )
    audio_path = generate_audio(explanation_text, 'explanation.mp3')
    return render_template('index.html', stage="explanation", explanation_text=explanation_text, explanation_audio=audio_path)

@app.route('/question')
def question():
    global current_index
    if current_index >= len(question_list):
        return redirect(url_for('summary'))

    q = question_list[current_index]
    audio_path = generate_audio(q['question'], 'question.mp3')
    return render_template('index.html', stage="question", question=q['question'], question_audio=audio_path)

@app.route('/check', methods=['POST'])
def check():
    global current_index
    user_answer = request.form['answer'].strip()
    current_question = question_list[current_index]
    correct_answer = current_question['answer'].strip()

    is_correct = (user_answer == correct_answer)
    user_answers.append({
        "question": current_question['question'],
        "your_answer": user_answer,
        "correct": is_correct,
        "correct_answer": correct_answer
    })

    current_index += 1

    if is_correct:
        feedback = "Correct! You're doing great!"
    else:
        feedback = f"Oops! The correct answer is {correct_answer}."

    feedback_audio = generate_audio(feedback, 'feedback.mp3')
    return render_template(
        'index.html',
        stage="feedback",
        feedback=feedback,
        feedback_audio=feedback_audio,
        next_question=(current_index < len(question_list))
    )

@app.route('/summary')
def summary():
    correct_count = sum(1 for a in user_answers if a['correct'])
    total = len(user_answers)
    summary_text = f"You answered {correct_count} out of {total} correctly! Keep practicing and you'll be a math star! 🎉"

    audio_path = generate_audio(summary_text, 'summary.mp3')
    return render_template('index.html', stage="summary", summary=summary_text, summary_audio=audio_path, answers=user_answers)

if __name__ == '__main__':
    app.run(debug=True)
