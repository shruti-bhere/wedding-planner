#  AI Wedding Planner Agent

A smart event planning assistant built with **Python**, **LangGraph**, and **Google Gemini**.

This agent uses a **Coordinator Architecture**. You give it a rough idea (e.g., *"Beach wedding in Miami for 50 guests"*), and a central Coordinator assigns tasks to specialized Agents (**Flight Specialist**, **Venue Scout**, and **DJ/Playlist Manager**) to build a complete itinerary.

---

##  Step 1: Install Requirements

You need to tell Python which libraries to use.

1.  **Create the file:** Create a new file named `requirements.txt` in your project folder.

2.  **Add the library names:** Paste the following list into `requirements.txt`:
    ```text
    langchain
    langchain-google-genai
    langchain-community
    langgraph
    tavily-python
    python-dotenv
    google-generativeai
    ```

3.  **Install them:** Open your terminal and run this command:
    ```bash
    pip install -r requirements.txt
    ```

---

##  Step 2: Configure API Keys

The agent needs keys to access Google (Reasoning) and Tavily (Search).

1.  **Create the file:** Create a new file named `.env` (note the dot at the start).

2.  **Add your keys:** Paste your keys inside like this:
    ```ini
    GOOGLE_API_KEY=AIzaSy...  <-- Replace with your actual key
    TAVILY_API_KEY=tvly-...   <-- Replace with your actual key
    ```

---

##  Step 3: Run the Application

This is how you start your Wedding Planner.

1.  **Run the command:** Type this in your terminal and hit Enter:
    ```bash
    python main.py
    ```

2.  **How to use it:**
    * You will see: `AI Wedding Planner is Initialized!`
    * Enter your request: `I want a wedding in Paris for 100 people with a Jazz vibe.`
    * **Watch the Magic:** You will see the **Coordinator** assigning tasks:
        **Flights Agent** will look for tickets.
        **Venue Agent** will find locations.
        **Playlist Agent** will create a song list.
    * The final itinerary will be printed at the end.

---

##  Troubleshooting Common Errors

### Error: `429 RESOURCE_EXHAUSTED`
**Reason:** You are sending requests too fast for the Google Free Tier.
**Solution:** The agents are working sequentially. If this happens, wait **60 seconds** and try again.

### Error: `404 Model Not Found`
**Reason:** The code might be using an old model name.
**Solution:** Check `src/graph.py` and ensure `model="gemini-flash-latest"` (or your available model).

### Error: `ImportError: cannot import name 'WeddingState'`
**Reason:** Python cannot find your `src` folder.
**Solution:** Make sure you are running the command `python main.py` from the **root folder** (outside of `src`), not inside `src`.

---

##  Project Files Structure
Your folder should look like this:
```text
wedding-planner/
├── .env                 # API Keys (Keep this private!)
├── main.py              # The Entry Point (Run this)
├── requirements.txt     # Library List
├── README.md            # Instructions
└── src/
    ├── __init__.py
    ├── config.py        # Environment Setup
    ├── graph.py         # The Coordinator & Agent Logic
    ├── state.py         # Data Structure (WeddingState)
    └── tools.py         # Search & Playlist Tools