# AI Movie Recommendation System

## Project Objective

This project is an AI-driven web application that recommends movies from user preferences. Users can enter a movie they already like and select a genre, audience, story pace, and movie era. The application also includes text-to-speech controls that read the recommendations aloud.

## Tools Used

- Python
- Streamlit for the web frontend
- FastAPI for the backend API
- Pandas for loading movie data
- Hugging Face Sentence Transformers for the AI embedding model
- Requests for frontend-to-backend communication
- Browser Web Speech API for text-to-speech

## AI Model Used

The application uses the pretrained Hugging Face model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

This modern Sentence Transformer model converts text into dense 384-dimensional semantic embeddings. Unlike TF-IDF, it can understand that words and phrases with similar meanings are related even when they do not use the exact same words.

The application embeds each movie's title, genres, and description. It also embeds the user's selected preferences, compares the normalized embeddings using cosine similarity, and returns the closest movie matches.

The model downloads automatically from Hugging Face during the first backend run. Later runs use the locally cached model and can work without an internet connection.

## Main Features

- Movie-title text input
- Dropdown lists for genre, audience, pacing, and era
- FastAPI endpoint that receives selected preferences
- Pretrained Sentence Transformer semantic embeddings
- Dense 384-dimensional vectors and cosine similarity
- Ranked movie recommendations with match scores
- Text-to-speech controls for reading recommendations aloud

## Project Structure

```text
.
├── backend/
│   ├── main.py
│   └── recommender.py
├── data/
│   └── movies.csv
├── streamlit_app_v2.py
├── requirements.txt
└── README.md
```

## Running Instructions

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

On Windows, if `python` and `pip` are not recognized, use:

```bash
py -m pip install -r requirements.txt
```

### 2. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload
```

Or on Windows:

```bash
py -m uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

You can test the API documentation at:

```text
http://127.0.0.1:8000/docs
```

### 3. Start the Streamlit frontend

Open a second terminal and run:

```bash
streamlit run streamlit_app_v2.py
```

Or on Windows:

```bash
py -m streamlit run streamlit_app_v2.py
```

The Streamlit app will run at:

```text
http://localhost:8501
```

## How It Works

1. The user selects movie preferences from dropdown lists in Streamlit.
2. Streamlit combines and sends the selected preferences to the FastAPI backend.
3. FastAPI passes the preferences to the embedding recommendation model.
4. The model calculates cosine similarity between the preference embedding and movie embeddings.
5. The backend returns the best matches.
6. Streamlit displays the recommended movies and can read them aloud using text-to-speech.

## Screenshots Required for Submission

Take these screenshots after running the project:

- Streamlit app showing recommendations
- FastAPI backend running in the terminal
- Optional: FastAPI docs page at `http://127.0.0.1:8000/docs`

## GitHub Submission

Push this folder to GitHub and submit the repository link on Blackboard before the deadline.
