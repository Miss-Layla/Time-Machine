# 1. 🎶 Billboard Time Machine 
*Automated Spotify playlist from the Billboard Hot 100 of any date in history*

With **Billboard Time Machine**, you can take a musical trip back in time:  
This Python tool scrapes the **Billboard Hot 100** for any given date and automatically creates a **Spotify playlist** with the most popular songs from that day.

This project combines **Web Scraping**, **API Integration**, and **Automation** – a perfect demonstration of my Python and API skills.

## 2. Features

- Choose any date (format: `YYYY-MM-DD`)
- Scrape the Billboard Hot 100 (artist + song title)
- Match songs with Spotify tracks via Spotipy
- Automatically create a playlist in your Spotify account
- Handle tracks not found on Spotify gracefully
- Unicode normalization for accurate searches

## 3. Motivation

I wanted to build a tool that:
- Uses **real-world APIs**
- Combines **automation** and **data extraction**
- Solves a fun, relatable problem for music lovers

The result is **Billboard Time Machine** – a project that lets users relive the soundtrack of any moment in seconds.

## 4. Tech Stack

- **Language:** Python 3.11  
- **Libraries:**  
  - `beautifulsoup4`, `lxml` – HTML parsing  
  - `requests` – HTTP requests  
  - `spotipy` – Spotify Web API  
  - `python-dotenv` – credential management  
  - `logging` – unified log output with multiple severity levels

## 5. Installation

```bash
git clone https://github.com/your-username/billboard-time-machine
cd billboard-time-machine
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

## 6. Required .env Variables

CLIENT_ID=your_spotify_client_id
SECRET_ID=your_spotify_secret_id

⚠️ Do not commit .env to GitHub – use .env.example as a public-safe template.

## 7. Usage
bash

python main.py
text

📅 Enter date (YYYY-MM-DD): 1998-07-15

🎵 Billboard Top 100 Songs:
 1. Brandy & Monica – The Boy Is Mine
 2. Shania Twain – You're Still The One
 ...

✅ Found: Brandy & Monica – The Boy Is Mine
✅ Found: Shania Twain – You're Still The One
❌ Not found: Artist XYZ – Song Z

🎉 Playlist 'TimeMachine 🎶' successfully added to your Spotify account!


## 8. Project Structure

├── main.py              # Entry point: user input, logging, orchestration
├── billboard.py         # Scrapes Billboard Hot 100 data
├── spoty.py             # Authenticates & interfaces with Spotify API
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment variables
├── README.md
└── token.txt            # Spotify cache (auto-generated)

Screenshot:
![structure.png](screenshots/structure.png)

## 9. Learning Highlights

✔️ This project demonstrates:
✔️ End-to-end scraping + API integration
✔️ Spotify OAuth2 flow & playlist manipulation
✔️ Realistic error logging with levels (info, warning, error)
✔️ Clean modular separation between scraper, logic, and execution
✔️ Use of .env for secure credential management

## 10. Screenshots

## 11. License
This project is licensed under the [MIT License](./LICENSE) – see the LICENSE file for details.

## 12. Contact
Jayla Mia

GitHub • LinkedIn: https://www.linkedin.com/in/layla-lea-a12095378/ • Email: layla_lea@pm.me
