# Project 05 – Weather App with Live OpenWeather API

## Project Description
This project is a Python-based Weather Application that fetches real-time weather information for different cities using the OpenWeather API.

## Features
- Fetches live weather data.
- Displays city name and temperature in Celsius.
- Shows humidity percentage.
- Displays weather description.
- Shows wind speed.
- Handles invalid city names and network errors.
- Securely stores the API key using a `.env` file.

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON
- Python-dotenv

## Installation

Install the required libraries:

```bash
pip install requests python-dotenv
```

## API Key Setup

1. Create a free account at https://openweathermap.org/.
2. Generate an API key.
3. Create a `.env` file in the project folder.
4. Add your API key:



**Important:** Never upload your `.env` file or API key to GitHub.

## How to Run

Run the following command:

```bash
python weather.py
```

Enter a city name to view its current weather information.

Press Enter without entering a city name to exit.

## Project Structure

```text
Weather-App-OpenWeather-API/
│
├── weather.py
├── .env
├── .gitignore
└── README.md
```

## Security
The API key is stored in the `.env` file and excluded from GitHub using `.gitignore`.

## Author
Dhivya

## Project
InternCircle – Python Programming – Project 05
