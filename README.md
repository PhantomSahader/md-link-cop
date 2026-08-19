# md-link-cop 🔍
A fast, concurrent command-line utility written in Python to scan and verify local and remote links within Markdown documentation.

## 🚀 The Problem it Solves
Over time, project documentation suffers from "link rot"—relative local file links break when files are renamed, and external URLs break when websites change. `md-link-cop` automates documentation health checks, making it perfect for developers to run locally or integrate into CI/CD pipelines to prevent broken links from merging.

## 🛠️ Features
- **Concurrent URL Verification:** Uses `asyncio` and `httpx` to verify dozens of remote URLs at once.
- **Smart Local Path Validation:** Resolves relative file paths on your computer to verify assets (images, guides) exist.
- **CI/CD Ready:** Exits with standard status codes (`0` for success, `1` for failures) to easily integrate into GitHub Actions.
- **Clean OOP Design:** Built using abstract base classes (`ABC`) and separation of concerns.

## ⚙️ Setup & Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/md-link-cop.git
   cd md-link-cop


   python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

   later, install dependences:
pip install -r requirements.txt
   to exeute this:
   python main.py .

   ## 💻 How to Run the Tool
To use the tool, you must tell it where your markdown files are located. 
### Option 1: Scan the current folder
If you want to scan the folder you are currently working in, use a dot (`.`):
```bash
python main.py .