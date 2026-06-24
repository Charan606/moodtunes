# 🎵 MoodTunes — My Learning Notes

My personal build journal. Every step explained in plain English so I can look back anytime.
Project: an AI music app — I type a vibe, the AI recommends songs.

**My ladder (where I'm headed):**
1. ✅ Get a blank app showing in my browser
2. ✅ Get my free AI key (Groq)
3. ✅ Make the AI reply once in the terminal
4. ✅ Add a text box to the page
5. ✅ Wire them together: type a vibe → AI answers
6. ✅ Give the AI a "music expert" personality
7. ✅ Make each song a clickable link (useful!)
8. ⬜ Put it online with a real link (GitHub + deploy)  ← *I am here*
9. ⬜ Make it remember the conversation (real chat)

---

## Core idea I keep forgetting (read this when overwhelmed)
I do NOT study first and then build. **I build, and learn each piece the moment I need it.**
One project, one coach, one step at a time. Saved reels go in a "later" folder. Focus is the skill.

---

# Rung 1 — Get a blank app on my screen

**Goal:** prove my setup works by showing one line of text in a browser. No AI yet.

### Step 1.1 — Move into my project folder
```
cd C:\Claude\Python
```
- `cd` = "change directory" = walk into a folder. The terminal is always "standing inside" one folder; `cd` is how I move around.

```
mkdir moodtunes
cd moodtunes
```
- `mkdir` = "make directory" = create a new folder called `moodtunes`.
- Then `cd moodtunes` walks into it. Now everything I do happens here.

### Step 1.2 — Install Streamlit
```
pip install streamlit
```
- `pip` = Python's app store. It downloads code other people wrote so I don't have to.
- **Streamlit** = a tool that turns plain Python into a web page. I write Python, it becomes a clickable website. No HTML/CSS needed. This is what lets a beginner build a real app fast.
- This runs once and takes a minute. I only install it one time.

### Step 1.3 — Write my first app
Create a file named `app.py` inside the `moodtunes` folder, and type:
```python
import streamlit as st

st.title("MoodTunes 🎵")
st.write("My AI music app — coming soon")
```
What each line means:
- `import streamlit as st` → "bring in the Streamlit tool, and let me call it `st` for short." Every app starts by importing the tools it needs.
- `st.title(...)` → puts a big heading on the page.
- `st.write(...)` → puts normal text on the page. (`st.write` is my Swiss-army knife — it can show text, numbers, tables, almost anything.)

### Step 1.4 — Run it
```
streamlit run app.py
```
- This starts a tiny web server on my own computer and opens my app in the browser (usually at http://localhost:8501).
- `localhost` = "this computer." The app is live, but only I can see it for now. Putting it on the real internet comes at Rung 8.
- To stop it later: click the terminal and press `Ctrl + C`.

**✅ Rung 1 is done when:** my browser shows "MoodTunes 🎵" and the text below it.

### Things that might go wrong (normal!)
- `'streamlit' is not recognized` → Windows can't find the command. **Fix that works every time:** run `python -m streamlit run app.py` instead, and install with `python -m pip install streamlit`. The `python -m` part tells Python to run the tool directly, skipping the Windows "can't find it" (PATH) problem. (If `python` isn't recognized either, use `py` instead.)
- `'python' is not recognized` → Python isn't on my PATH; tell the coach and we'll fix it.
- A blank page → check the file is named exactly `app.py` and I ran the command from inside the `moodtunes` folder.

---

## 🧠 New words I learned in Rung 1
| Word | Plain meaning |
|------|---------------|
| terminal | the text window where I type commands to my computer |
| `cd` | move into a folder |
| `mkdir` | make a new folder |
| `pip` | Python's app store (installs code libraries) |
| library / package | a bundle of pre-written code I can reuse |
| Streamlit | turns my Python into a web page |
| `import` | bring a tool into my file so I can use it |
| run / server | start the app so I can see it in the browser |
| localhost | "my own computer" (only I can see it yet) |

---

# Rung 2 — Get my free AI key (Groq)

**Goal:** get a free "key" that lets my app talk to an AI brain over the internet.

### What MoodTunes actually is (so I stop second-guessing)
- It's an **AI music recommender**: I type a vibe → it suggests songs (title, artist, why).
- It **recommends**, it does NOT **play** the audio. Playing real songs = licensing + a big player UI = a separate, harder project. MoodTunes is the *brain*, not the jukebox.
- Plugging this AI into other apps (Echo, SimpMusic) = advanced, "someday" idea. For now: build it standalone and FINISH it.

### What's an API and an API key? (key concept)
- I don't build the AI myself — I borrow one that already exists, over the internet.
- **API** = a way for my code to talk to someone else's service. Like a waiter: my app places an order ("songs for a rainy night"), the API carries it to the AI and brings back the reply.
- **API key** = my personal password for that service. It proves the request is mine. **Keep it secret — never put it on GitHub or share it.**
- **Groq** = a company that runs powerful AI models (Llama) with a generous FREE tier, no credit card.

### Steps
1. Go to **console.groq.com** and sign up (Google or GitHub login is fine).
2. In the menu, find **API Keys** → **Create API Key** → give it any name.
3. **Copy it** (it starts with `gsk_`) and paste it somewhere safe for now (e.g. a temporary note). I usually only get to see it once.
4. Next rung I'll use it — but I'll keep it in a separate secret file, NOT typed into my code, so it never leaks.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| API | how my code talks to another service over the internet |
| API key | my secret password for that service (never share it) |
| Groq | free provider of the AI model my app will use |
| LLM | "large language model" — the AI brain (e.g. Llama) that understands text |

---

# Rung 3 — Make the AI reply once (the "aha" moment)

**Goal:** a tiny script that sends a message to the AI and prints its answer in my terminal. No web page yet — just proof the brain works.

### Step 3.1 — Install the tools that talk to the AI
```
python -m pip install openai python-dotenv
```
- `openai` = the library that sends messages to AI models. (Groq speaks the same "language" as OpenAI, so we reuse this same tool — handy.)
- `python-dotenv` = lets my code read secrets from a separate `.env` file, so my key never sits inside my code.

### Step 3.2 — Put my key in a secret file
Create a file named exactly `.env` (just dot-e-n-v, no name before the dot) in the `moodtunes` folder, with ONE line:
```
GROQ_API_KEY=gsk_my_real_key_here
```
- This file holds my secret, separate from my code. Later (GitHub rung) I'll make sure it's never uploaded.

### Step 3.3 — Write the test script
Create `test_ai.py`:
```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                       # read the .env file so my key is available

client = OpenAI(                     # set up the connection to the AI
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",   # point it at Groq
)

response = client.chat.completions.create(   # send a message, get an answer
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": "Recommend 3 chill songs for a rainy night."}
    ],
)

print(response.choices[0].message.content)   # show just the AI's text
```
Line by line:
- `load_dotenv()` → loads my secret key from `.env`.
- `os.getenv("GROQ_API_KEY")` → fetches that key.
- `OpenAI(... base_url=Groq)` → opens a phone line to Groq's AI.
- `client.chat.completions.create(...)` → the actual call: I send a `messages` list (my request) and pick a `model` (the Llama brain).
- `messages` is a list of turns. `"role": "user"` = me talking. `"content"` = what I say.
- `response.choices[0].message.content` → digs the AI's reply text out of the response and `print` shows it.

### Step 3.4 — Run it
```
python test_ai.py
```
**✅ Rung 3 is done when:** the terminal prints 3 song recommendations. That's the AI brain working!

### ⚠️ Gotchas I hit (and how I fixed them)
- **`>>>` vs `PS C:\...>`**: `>>>` means I'm *inside Python* (only Python code works there) — type `exit()` to leave. `PS C:\...>` is the *terminal* — that's where commands like `python test_ai.py` go.
- **Running in VS Code**: open the built-in terminal with `Ctrl + ` (backtick). For a simple script I can also just open the file and click the ▶ "Run Python File" button (top-right). The ▶ button does NOT work for Streamlit — that always needs `python -m streamlit run app.py` in the terminal.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| library | reusable code I install (here: `openai`, `dotenv`) |
| `.env` file | a private file holding secrets, kept out of my code |
| client | the object that holds my connection to the AI |
| model | which AI brain I'm using (`llama-3.3-70b-versatile`) |
| messages / role | the conversation I send; `user` = me, `assistant` = the AI |
| response | the AI's full reply (I pull the text out of it) |

---

# Rung 4 — Put a text box on my app page

**Goal:** move from the terminal to my actual web app. Add a box where the user types a vibe, and a button. No AI wired in yet — just proving the box + button work.

### The code (in app.py)
```python
import streamlit as st

st.title("MoodTunes 🎵")
st.write("Tell me your vibe and I'll find songs for you.")

user_vibe = st.text_input("What's your mood or vibe?")

if st.button("Find songs"):
    st.write("You asked for:", user_vibe)
```
Line by line:
- `st.text_input("...")` → draws a **text box** on the page. Whatever the user types is saved into the `user_vibe` variable. The quoted text is the label above the box.
- `if st.button("Find songs"):` → `st.button(...)` draws a button that becomes `True` the instant it's clicked. `if` = "only run the indented lines below when it's clicked."
- `st.write("You asked for:", user_vibe)` → echoes back what they typed (just a test for now).

### Run it (Streamlit needs the terminal, not the ▶ button)
```
python -m streamlit run app.py
```
**✅ Rung 4 is done when:** I type something, click the button, and the page repeats my text back.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| `st.text_input` | a box on the page for the user to type into |
| `st.button` | a clickable button; `True` when clicked |
| `if` | run the indented code only when something is true |
| variable | a labeled box that stores a value (e.g. `user_vibe`) |

---

# Rung 5 — Wire the AI into the page (MoodTunes becomes real!)

**Goal:** clicking "Find songs" sends my vibe to the AI and shows real recommendations on the page. This merges the engine (Rung 3) with the page (Rung 4).

### The full app.py
```python
import os
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

st.title("MoodTunes 🎵")
st.write("Tell me your vibe and I'll find songs for you.")

user_vibe = st.text_input("What's your mood or vibe?")

if st.button("Find songs"):
    with st.spinner("Finding songs for you..."):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": f"Recommend 5 songs for this vibe: {user_vibe}. For each, give the song title, artist, and one short reason it fits."}
            ],
        )
    st.write(response.choices[0].message.content)
```

### What's new vs before
- **Engine moved to the top**: the imports + `load_dotenv()` + `client = OpenAI(...)` are copied from `test_ai.py` so the whole app can use the AI.
- **`with st.spinner("..."):`** → shows a loading animation while the AI thinks. `with` = "do this while the inside runs, then stop automatically."
- **f-string**: `f"... {user_vibe} ..."` → the `f` lets me drop a variable's value into text. `{user_vibe}` becomes whatever the user typed. **This is how the user's input reaches the AI.**
- **`st.write(response...content)`** → shows the AI's reply on the page instead of the terminal.

### The flow now
user types vibe → clicks button → my code puts the vibe into a prompt → sends to AI → shows songs on the page.

**✅ Rung 5 is done when:** I type a vibe, click the button, and real song recommendations appear on the page. **This is a working AI app.**

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| f-string | text with `f"..."` where `{variable}` gets replaced by its value |
| `with` | run some setup/cleanup around a block (here: show/hide a spinner) |
| `st.spinner` | a loading animation while something slow runs |
| prompt | the instruction text I send to the AI |

---

# Rung 6 — Give the AI a "music expert" personality (system prompt)

**Goal:** control HOW the AI answers — its tone and format — by giving it instructions before the user talks. This is called a **system prompt**, and it's one of the most important tools in AI engineering.

### The change (only the `messages` list changes)
```python
messages=[
    {"role": "system", "content": "You are MoodTunes, a friendly music expert with great taste across every genre. Recommend REAL songs that fit the user's vibe. Format each as **Song — Artist**, then one short sentence on why it fits. Keep it tight and skimmable. Never invent songs that don't exist."},
    {"role": "user", "content": f"Recommend 5 songs for this vibe: {user_vibe}."}
]
```

### What's new
- A second item in `messages` with **`"role": "system"`**. The three roles:
  - `system` = the AI's instructions / personality (the rules). Set once, before the conversation.
  - `user` = the person talking (me / the app's user).
  - `assistant` = the AI's replies (we'll use this in Rung 7 for memory).
- The system message shapes tone + format for everything the AI says. Change it and the whole vibe of the app changes — no other code needed.

**✅ Rung 6 is done when:** recommendations come back cleanly formatted (bold song — artist, one-line reason) and feel like a knowledgeable friend.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| system prompt | hidden instructions that set the AI's role, tone, and rules |
| role: system / user / assistant | who's "speaking" in the message list |

---

# Rung 7 — Make each song a clickable link (now it's useful!)

**Goal:** turn each recommendation into a clickable link that opens a YouTube search for that song, so I can actually play it. This is "Layer 1" of making MoodTunes useful — and it needs ZERO new code, just a smarter system prompt.

### The change (only the system message)
```python
{"role": "system", "content": "You are MoodTunes, a friendly music expert with great taste across every genre. Recommend 5 REAL songs that fit the user's vibe. Format each as a clickable Markdown link to a YouTube search, exactly like: **[Song — Artist](https://www.youtube.com/results?search_query=Song+Artist)** — put the song and artist in the link text AND in the search_query, replacing spaces with +. After the link, add one short sentence on why it fits. Keep it tight. Never invent songs that don't exist."},
```

### Why this works
- **Markdown links** look like `[text to show](the-web-address)`. Streamlit's `st.write` already understands Markdown, so it turns that into a real clickable link — no extra code.
- I use a **YouTube *search* URL** (`youtube.com/results?search_query=...`) instead of a direct video, because I don't know the exact video ID — a search reliably lands on the song.
- All I did was *describe the format I want in plain English*. That's the power of the system prompt again.

**✅ Rung 7 is done when:** each song title is clickable and opens YouTube for that track.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| Markdown link | `[shown text](url)` — renders as a clickable link |
| YouTube search URL | a link that runs a search, e.g. `youtube.com/results?search_query=...` |

---

# Rung 8 — Put MoodTunes online (GitHub + deploy)

**Goal:** get my code on GitHub and the app live on the internet with a public link for my resume. This is the biggest rung — done in small pieces.

### Concepts
- **Git** = a tool on my computer that saves snapshots ("commits") of my code. Like save points in a game.
- **GitHub** = a website that stores those snapshots online — cloud backup + my public portfolio. (My account: github.com/Charan606)
- **commit** = one save point, with a message describing what changed.
- **push** = upload my commits from my computer to GitHub.
- **Streamlit Community Cloud** = a free service that runs my app from my GitHub repo and gives it a public URL.

### ⚠️ CRITICAL — protect my key BEFORE pushing
My `.env` holds my secret API key. It must NEVER go to GitHub. I create a `.gitignore` file that tells Git to ignore it. (Skipping this = leaking my key to the world.)

### Steps (we do these one at a time)
1. Check Git is installed: `git --version`. (If missing, install from git-scm.com.)
2. Create `.gitignore` in the moodtunes folder containing:
   ```
   .env
   __pycache__/
   venv/
   ```
3. First save point:
   ```
   git init
   git add .
   git commit -m "MoodTunes: AI music recommender (working MVP)"
   ```
4. Make a new EMPTY public repo on GitHub called `moodtunes`.
5. Connect + upload:
   ```
   git branch -M main
   git remote add origin https://github.com/Charan606/moodtunes.git
   git push -u origin main
   ```
6. Deploy: share.streamlit.io → New app → pick the `moodtunes` repo → main file `app.py`.
7. Add my key on Streamlit: app Settings → Secrets → paste `GROQ_API_KEY="gsk_my_key"`.
8. Get my public link → put it in this README and on my resume.

### 🧠 New words
| Word | Plain meaning |
|------|---------------|
| Git | tool that tracks versions of my code (local save points) |
| GitHub | website that stores my code online (portfolio + backup) |
| commit | one save point with a message |
| push | upload commits to GitHub |
| `.gitignore` | list of files Git should NOT track/upload (e.g. `.env`) |
| deploy | put my app on the internet so anyone can use it |

---

*(Rung 9 notes — conversation memory — come after it's live.)*
