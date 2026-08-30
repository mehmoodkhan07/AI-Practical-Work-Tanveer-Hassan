# Complete Execution Instructions — Artificial Intelligence Practical Work

## Student Information
- **Student Name**: Tanveer Hassan
- **Student ID**: CSC-22F-142
- **Assignment**: Artificial Intelligence Practical Work
- **Assignment Deadline**: 21 August 2026

---

## ⚠️ Gemini Free-Tier Rate Limit Note

All scripts use **`gemini-2.5-flash-lite`** model via the Gemini API free tier.

The free tier allows **20 requests per day** per model. If the quota is exceeded, the scripts include a **smart retry** system that:
1. Detects the `429 RESOURCE_EXHAUSTED` error automatically.
2. Parses the `retryDelay` from the API response.
3. Waits the exact required seconds, then retries (up to 6 times).

You will see messages like:
```
[GEMINI API RATE LIMIT] Quota limit reached. Auto-waiting 25s for API reset (Attempt 1/6)...
```
Just wait — the script will continue automatically. **Do NOT press Ctrl+C.**

---

## 🛠️ 1. Prerequisites & Navigation

Make sure you are in the root project directory in PowerShell:

```powershell
cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan"
```

---

## 🔑 2. Environment (.env) Configuration

Each problem subfolder contains its own pre-configured `.env` file containing:

```env
GEMINI_API_KEY="your_gemini_api_key_here"
```

*(Note: `.env` files are excluded by `.gitignore` so your API key remains safe).*

---

## 🚀 3. How to Run Each Problem

### 🔹 Problem 1: First AI Agent (Translator Agent)

1. Open PowerShell and navigate to Problem 1:
   ```powershell
   cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan\Problem-1-First-Agent"
   ```
2. Run the main script:
   ```powershell
   uv run main.py
   ```
3. **Expected Output**: The Agent translates English into Urdu featuring your name:
   > `میرا نام تنویر حسن ہے (اسٹوڈنٹ آئی ڈی: CSC-22F-142) اور میں مصنوعی ذہانت کا طالب علم ہوں۔`

---

### 🔹 Problem 2: Build an AI Chatbot Using Chainlit

1. Navigate to Problem 2:
   ```powershell
   cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan\Problem-2-Chainlit-Chatbot"
   ```
2. Launch the Chainlit Web Server:
   ```powershell
   uv run chainlit run main.py -w
   ```
3. Open your browser and go to: `http://localhost:8000`
4. **Interaction**: Type any message (e.g. `"Hello Chatbot!"`). The chatbot responds with a personalized welcome message for `Tanveer Hassan (CSC-22F-142)`.
5. Press `Ctrl + C` in PowerShell to stop the server when done.

---

### 🔹 Problem 3: Build Your Own ChatGPT with Python (Stateful Memory)

1. Navigate to Problem 3:
   ```powershell
   cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan\Problem-3-Own-ChatGPT"
   ```

2. **Option A — Run Automated Stateful Memory Test**:
   ```powershell
   uv run test_stateful.py
   ```
   **Expected Output**:
   - Turn 1: User introduces `Tanveer Hassan` & `CSC-22F-142`.
   - Turn 2: User asks `"What is my name and student ID?"` -> Assistant recalls `Tanveer Hassan` & `CSC-22F-142`.

3. **Option B — Run Interactive Web UI**:
   ```powershell
   uv run chainlit run main.py
   ```
   Open `http://localhost:8000` in your web browser.

---

### 🔹 Problem 4: Tool Calling & Local Context (`RunContextWrapper`)

1. Navigate to Problem 4:
   ```powershell
   cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan\Problem-4-Tool-Calling"
   ```
2. Run the tool script:
   ```powershell
   uv run tool.py
   ```
3. **Expected Output**:
   - *Part A*: Answers general query (`"Who is the founder of Pakistan?"` -> *Muhammad Ali Jinnah*).
   - *Part B*: Executes `@function_tool` with Local Context (`UserInfo(name="Tanveer Hassan", uid="CSC-22F-142")`):
     > `Tanveer Hassan (Student ID: CSC-22F-142) is 22 years old and pursuing Artificial Intelligence.`

---

### 🔹 Problem 5: Agent Handoffs (Multi-Agent Delegation)

1. Navigate to Problem 5:
   ```powershell
   cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan\Problem-5-Handoffs"
   ```
2. Run the handoffs script:
   ```powershell
   uv run handoffs.py
   ```
3. **Expected Output**:
   The `Triage Agent` evaluates the user's order complaint (`"My order arrived 10 days late and damaged"`) and automatically hands off the query to the specialized `Refund Agent`, returning a response addressing `Tanveer Hassan (CSC-22F-142)`.

---

## 📄 4. Submission Files

1. **Google Classroom Submission PDF**:
   - PDF Location: `Artificial_Intelligence_Practical_Work_Tanveer_Hassan.pdf`
   - To re-build the PDF report at any time:
     ```powershell
     cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan"
     python generate_pdf_report.py
     ```

2. **GitHub Submission**:
   - All code is tracked in a local Git repository.
   - To push to your GitHub account:
     ```powershell
     cd "C:\Users\SKY TECH\.gemini\antigravity-ide\scratch\AI-Practical-Work-Tanveer-Hassan"
     git remote add origin <YOUR_GITHUB_REPO_URL>
     git branch -M main
     git push -u origin main
     ```

---

## 📋 Quick Reference Table

| Problem | Description | Command |
| :--- | :--- | :--- |
| **Problem 1** | First AI Agent | `cd Problem-1-First-Agent` <br> `uv run main.py` |
| **Problem 2** | Chainlit Web Chatbot | `cd Problem-2-Chainlit-Chatbot` <br> `uv run chainlit run main.py -w` |
| **Problem 3** | Stateful ChatGPT | `cd Problem-3-Own-ChatGPT` <br> `uv run test_stateful.py` |
| **Problem 4** | Tool Calling & Local Context | `cd Problem-4-Tool-Calling` <br> `uv run tool.py` |
| **Problem 5** | Agent Handoffs | `cd Problem-5-Handoffs` <br> `uv run handoffs.py` |
