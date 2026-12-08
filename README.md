# Weather Dashboard (GISMA M602 Computer Programming)

Desktop weather dashboard in Python/Tkinter using the OpenWeatherMap API: current weather, favourites, and a forecast chart. MSc coursework.

## Run

```bash
cd weather_dashboard
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENWEATHER_API_KEY=your_key_here   # never commit this
python main.py
```

## Security note

An earlier commit contained a hard-coded API key. That key is still in git history and is treated as compromised: it must be revoked in the OpenWeatherMap account. The code now reads `OPENWEATHER_API_KEY` from the environment. Gitleaks runs on every push (`.github/workflows/secret-scan.yml`).
