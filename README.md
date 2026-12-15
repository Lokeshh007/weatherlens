# WeatherLens

WeatherLens is a Flask web app for checking current weather by city. It fetches data from OpenWeatherMap and renders a responsive weather card with Jinja2.

## Features

- Search by city name. Try `Jaipur` or `Jaipur,IN`.
- Choose Celsius or Fahrenheit before searching.
- View current conditions, humidity, wind speed and compass direction.
- See sunrise and sunset in the searched city's local time.
- Get clear messages for missing API keys, unknown cities and service errors.

## Run locally

You need Python 3, pip and an [OpenWeatherMap API key](https://home.openweathermap.org/api_keys).

From the project folder on macOS or Linux, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in your editor and replace `your_api_key_here` with your own key. Keep `.env` local. The repository includes `.env.example` so anyone can create their own configuration.

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Search for Jaipur, try both temperature units, then enter an invalid city to see the error state.

## How it works

The HTML form posts the city and temperature unit to Flask. The server calls the [OpenWeatherMap Current Weather API](https://openweathermap.org/current) using Requests. The Python app formats the API response and passes it to a Jinja2 template. The interface uses HTML and CSS with no JavaScript.

## Project structure

```text
weatherlens/
├── app.py
├── Util_Functions.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── static/
│   └── style.css
└── templates/
    └── index.html
```

Built by Lokesh Kumar Saini.
