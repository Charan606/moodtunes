import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1",
)
st.title("MoodTunes🎵")
st.write("My AI music app - Coming soon")

user_vibe = st.text_input("What is your mood like today?")

if st.button("Find song"):
    with st.spinner("Finding songs for you...."):
        response = client.chat.completions.create(
            model= "llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content" : f"Recommend 5 songs for this vibe:{user_vibe}"},
                {"role": "system", "content": "You are MoodTunes, a friendly music expert with great "
                "taste across every genre. Recommend 5 REAL songs that fit the user's vibe. Format each "
                "as a clickable Markdown link to a YouTube search, exactly like: **[Song — Artist](https://www.youtube.com/results?search_query=Song+Artist)** "
                "— put the song and artist in the link text AND in the search_query, replacing spaces with +"
                ". After the link, add one short sentence on why it fits. Keep it tight. Never invent songs that don't exist."},
            ],
        )
    st.write(response.choices[0].message.content)