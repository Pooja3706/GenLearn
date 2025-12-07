# Synthesis Tutor - Command Reference

## 🚀 Running the Application

### Start the Flask Server
```bash
python app.py
```

### Start in Background (Windows PowerShell)
```powershell
Start-Process python -ArgumentList "app.py" -WindowStyle Hidden
```

### Start in Background (Alternative)
```bash
python app.py &
```

---

## 📦 Installation & Dependencies

### Install Required Packages
```bash
pip install -r requirements.txt
```

### Install Individual Packages
```bash
pip install Flask
pip install gTTS
```

### Check Installed Packages
```bash
pip list | findstr Flask
pip list | findstr gTTS
```

---

## 🔍 Checking Server Status

### Check if Port 5000 is in Use
```bash
netstat -ano | findstr :5000
```

### Test Server Response
```powershell
Invoke-WebRequest -Uri http://localhost:5000 -UseBasicParsing
```

### Check Server Status (Simple)
```powershell
curl http://localhost:5000
```

---

## 🛑 Stopping the Server

### Find Python Process
```bash
tasklist | findstr python
```

### Kill Process by PID (replace PID with actual process ID)
```bash
taskkill /PID <PID> /F
```

### Kill All Python Processes (Use with caution!)
```bash
taskkill /IM python.exe /F
```

---

## 🎵 Audio Generation

### Generate Audio Files Manually
```bash
python generate_audio.py
```

---

## 🧪 Testing

### Test Flask Installation
```bash
python -c "import flask; print(flask.__version__)"
```

### Test gTTS Installation
```bash
python -c "from gtts import gTTS; print('gTTS installed successfully')"
```

---

## 📁 File Management

### View Project Structure
```bash
tree /F
```

### List Python Files
```bash
dir *.py
```

### List JSON Files
```bash
dir *.json
```

---

## 🌐 Access URLs

- **Local:** http://localhost:5000
- **Network:** http://127.0.0.1:5000
- **External Access:** http://<your-ip>:5000 (if firewall allows)

---

## 🔧 Development Commands

### Run with Auto-Reload (Flask default)
```bash
python app.py
```
*Note: Debug mode is enabled in app.py, so auto-reload is active*

### Run on Different Port
Edit `app.py` and change:
```python
app.run(debug=True, port=8080)
```

### Run on All Interfaces (for network access)
Edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0')
```

---

## 📝 Quick Reference

| Task | Command |
|------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Run server | `python app.py` |
| Check server | `netstat -ano \| findstr :5000` |
| Stop server | `taskkill /PID <PID> /F` |
| Generate audio | `python generate_audio.py` |
| Test connection | `curl http://localhost:5000` |

---

## ⚠️ Troubleshooting

### Port Already in Use
```bash
# Find what's using port 5000
netstat -ano | findstr :5000

# Kill the process
taskkill /PID <PID> /F
```

### Module Not Found Error
```bash
pip install -r requirements.txt
```

### Permission Denied
Run PowerShell/Command Prompt as Administrator

