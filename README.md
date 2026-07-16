# 🤖 Jarvis: AI Autonomous Assistant

**Jarvis** is an intelligent command-line based Desktop Automation Assistant designed to optimize user productivity and streamline human-computer interaction. Built using Python, the system utilizes light-weight Natural Language Processing (NLP) techniques, case-insensitive prefix filtering, and dynamic string parsing to translate standard text commands into automated system and web operations.

---

## 🌟 Key Features

*   **Web Automation & Chrome Routing:** Dynamically processes prefixes like `open`, `play`, and `search` to trigger targeted Google searches and automated YouTube media streams.
*   **Native Windows App Integration:** Instant launching of localized application layers like Notepad, Calculator, and Visual Studio directly from the terminal without manual GUI navigation.
*   **Low-Overhead Hardware Diagnostics:** Features real-time system telemetry to fetch CPU core utilization and live battery statistics using lightweight diagnostics.
*   **Office Suite Fallback Logic:** Implements smart programmatic logical checks (e.g., fallback routing between MS Office and WPS Office) to handle document application execution seamlessly.
*   **Graceful Crash Prevention:** Equipped with a fail-safe catch-all fallback mechanism that intercepts unknown syntax and routes it to global web search engines instead of crashing.

---

## 🛠️ Tech Stack & Libraries Used

*   **Language:** Python 3.x
*   **Libraries & Modules:**
    *   `pyttsx3` (Text-to-Speech voice engine configured with SAPI5 for audio feedback)
    *   `psutil` (Process and system utilities for CPU & Battery diagnostics)
    *   `webbrowser` (Native routing interface for custom browser automation)
    *   `os` & `sys` (Operating system abstraction layers for application launching)
    *   `datetime` (For dynamic time-based greetings)
*   **IDE:** Visual Studio 2022 / VS Code

---

## 🚀 How It Works

The system operates on an **intent-parsing behavioral architecture**
1. **Sanitization:** Cleans and normalizes incoming terminal text input to lowercase and strips outer whitespaces.
2. **Intent Matching:** Passes the input through a priority-ordered condition tree.
3. **Execution:** Extracts action entities (like song names or search terms) and immediately fires low-level command handlers or system execution hooks.

---

## ⚙️ Setup & Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/jarvis-ai-assistant.git](https://github.com/yourusername/jarvis-ai-assistant.git)
   cd jarvis-ai-assistant
