# 🎓 Synthesis Tutor - Interactive AI Learning Application

An interactive web-based tutoring application built with Flask that provides an engaging learning experience with video introductions, audio explanations, and interactive quizzes. Perfect for teaching mathematics concepts with real-time feedback.

## ✨ Features

- 🎥 **Video Introduction**: Start with an engaging tutor video
- 🔊 **Audio Explanations**: Text-to-speech powered explanations of concepts
- ❓ **Interactive Quizzes**: Answer questions and get instant feedback
- 🎯 **Real-time Feedback**: Audio and visual feedback for each answer
- 📊 **Performance Summary**: View detailed results at the end of each session
- 🎨 **Simple UI**: Clean and user-friendly interface

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **Text-to-Speech**: gTTS (Google Text-to-Speech)
- **Frontend**: HTML, CSS, Jinja2 Templates
- **Data Storage**: JSON files

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.7 or higher
- pip (Python package manager)
- Internet connection (required for gTTS)

## 🚀 Installation

1. **Clone or download this repository**
   ```bash
   cd synthesis_tutor
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   This will install:
   - Flask
   - gTTS (Google Text-to-Speech)

## 🎮 How to Run

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your web browser**
   - Navigate to: `http://localhost:5000`
   - Or: `http://127.0.0.1:5000`

3. **Start learning!**
   - Watch the introduction video
   - Click "Ask for Explanation" to learn about the topic
   - Click "Start Questions" to begin the quiz
   - Answer questions and receive feedback
   - View your summary at the end

## 📁 Project Structure

```
synthesis_tutor/
│
├── app.py                 # Main Flask application
├── generate_audio.py      # Utility script for generating audio files
├── questions.json         # Quiz questions and answers
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── COMMANDS.md           # Command reference guide
│
├── templates/
│   └── index.html        # Main HTML template
│
└── static/
    ├── audio/            # Generated audio files
    │   ├── explanation.mp3
    │   ├── question.mp3
    │   ├── feedback.mp3
    │   ├── summary.mp3
    │   └── ...
    └── tutor_video.mp4   # Introduction video
```

## 📝 Application Flow

1. **Home Page** (`/`)
   - Displays the tutor introduction video
   - Resets quiz progress

2. **Explanation** (`/explanation`)
   - Provides audio explanation of the topic (currently Addition)
   - Generates audio file dynamically

3. **Questions** (`/question`)
   - Displays questions from `questions.json`
   - Plays audio version of each question
   - Tracks progress through questions

4. **Feedback** (`/check`)
   - Validates user answers
   - Provides immediate audio and visual feedback
   - Moves to next question or summary

5. **Summary** (`/summary`)
   - Shows final score and performance
   - Displays all questions with correct/incorrect status
   - Option to restart the quiz

## 📊 Current Quiz Questions

The application currently includes these questions (in `questions.json`):

1. "What is 5 plus 3?" → Answer: 8
2. "What is 9 minus 4?" → Answer: 5
3. "What is 2 times 3?" → Answer: 6

## 🔧 Customization

### Adding New Questions

Edit `questions.json` to add more questions:

```json
{
  "questions": [
    {
      "question": "Your question here?",
      "answer": "Correct answer"
    }
  ]
}
```

### Changing the Topic

Modify the explanation text in `app.py` (line 31-36) to change the topic:

```python
explanation_text = (
    "Your custom explanation text here..."
)
```

### Modifying Audio Settings

The audio generation uses gTTS with English language. To change language, modify the `generate_audio` function in `app.py`:

```python
tts = gTTS(text=text, lang='en')  # Change 'en' to your desired language code
```

## 🎵 Audio Generation

Audio files are generated dynamically when needed. You can also generate them manually:

```bash
python generate_audio.py
```

**Note**: Audio generation requires an active internet connection as gTTS uses Google's Text-to-Speech service.

## 🌐 Server Configuration

### Default Settings
- **Host**: localhost (127.0.0.1)
- **Port**: 5000
- **Debug Mode**: Enabled

### Running on Different Port

Edit `app.py` line 91:

```python
app.run(debug=True, port=8080)  # Change 8080 to your desired port
```

### Allowing Network Access

To access from other devices on your network:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

**Warning**: Only use this on trusted networks. Debug mode should be disabled in production.

## 🐛 Troubleshooting

### Port Already in Use

If port 5000 is already in use:

1. Find the process using the port:
   ```bash
   netstat -ano | findstr :5000
   ```

2. Kill the process (replace `<PID>` with the process ID):
   ```bash
   taskkill /PID <PID> /F
   ```

3. Or change the port in `app.py`

### Module Not Found Error

Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Audio Not Playing

- Ensure you have an internet connection (gTTS requires it)
- Check browser audio settings
- Verify audio files are being generated in `static/audio/`

### Video Not Playing

- Ensure `static/tutor_video.mp4` exists
- Check video file format (MP4 recommended)
- Verify file path in `app.py`

## 📚 Additional Resources

- **Command Reference**: See `COMMANDS.md` for a complete list of useful commands
- **Flask Documentation**: https://flask.palletsprojects.com/
- **gTTS Documentation**: https://gtts.readthedocs.io/

## 🔒 Security Notes

- This application runs in debug mode by default (development only)
- For production use, disable debug mode:
  ```python
  app.run(debug=False)
  ```
- Do not expose debug mode to public networks
- Validate and sanitize all user inputs in production

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📧 Support

For issues or questions, please check:
1. The troubleshooting section above
2. The COMMANDS.md file for command reference
3. Flask and gTTS documentation

## 🎯 Future Enhancements

Potential improvements:
- [ ] Support for multiple topics/subjects
- [ ] User authentication and progress tracking
- [ ] Database integration for questions
- [ ] Multiple language support
- [ ] Advanced analytics and reporting
- [ ] Mobile-responsive design improvements
- [ ] Offline audio generation support

---

**Happy Learning! 🎓✨**

