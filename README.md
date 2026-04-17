# 🎧 AI Music Recommender

An intelligent music discovery app that takes your favorite artist and returns similar artists using AI + music metadata. Built with **Gemini**, the MusicBrainz API, and designed for future integration with Spotify.

---

## 🚀 Overview

This app allows users to:

1. Input their favorite artist (e.g. _Drake_)
2. Use AI (Gemini) to understand the artist’s genre and style
3. Fetch metadata from MusicBrainz
4. Recommend **3 similar artists**
5. (Future) Generate a Spotify playlist automatically

---

## 🧠 How It Works

The system is built around **two core functions**:

### 1. `getArtistData(artistName)`

Fetches metadata about the artist, including:

- Genres (tags)
- Basic artist info
- MusicBrainz ID

👉 Uses:

- MusicBrainz Artist Search API
- MusicBrainz Artist Details API (`tags`)

---

### 2. `getSimilarArtists(genres)`

Uses extracted genre tags to:

- Search for artists with similar tags
- Filter out the original artist
- Return top 3 recommendations

---

## 🤖 Gemini Integration

Gemini is used to:

- Interpret user input
- Refine genre understanding
- Improve recommendation quality beyond raw tags

Example prompt:

```text
My favourite artist is Drake. Please recommend 3 similar artists based on genre and style.

{
  "input": "Drake",
  "genres": ["hip hop", "rap", "trap"],
  "expandedGenres": [
    "hip hop",
    "rap",
    "trap",
    "contemporary r&b",
    "pop rap"
  ],
  "recommendations": [
    "Travis Scott",
    "Future",
    "Lil Baby"
  ]
}
```
