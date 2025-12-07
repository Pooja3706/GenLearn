from gtts import gTTS
import os

# Function to generate MP3 files
def generate_audio(text, filename):
    """
    This function generates an audio file from text and saves it to the specified filename.
    
    :param text: Text that will be converted to speech.
    :param filename: Filename where the MP3 file will be saved (e.g., 'explanation.mp3').
    """
    tts = gTTS(text=text, lang='en')
    # Save the generated audio to static/audio folder
    audio_path = os.path.join('static', 'audio', filename)
    tts.save(audio_path)
    print(f"Audio saved at: {audio_path}")
    return audio_path

# Example usage for explanation, question, and compliment audio

# Explanation of the topic
explanation_text = (
    "Today we are learning about addition. "
    "Addition means putting two or more numbers together to make a new total. "
    "For example, 2 plus 3 equals 5."
)
generate_audio(explanation_text, 'explanation.mp3')

# Example question (This would come from your JSON file dynamically)
question_text = "What is 3 plus 4?"
generate_audio(question_text, 'question.mp3')

# Compliment for correct answer
compliment_text = "Correct! You're doing great. Let's try another question."
generate_audio(compliment_text, 'compliment.mp3')
