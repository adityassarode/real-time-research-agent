# Real-Time Research Agent

A real-time research agent built in Python using LangChain and Google's Gemini API. Ask it questions and it can search the web, retrieve current weather conditions, and check the current time for locations worldwide.

## Features

The agent integrates three tools:

- **`tavily_search`**: Searches the web for real-time information and relevant sources.
- **`get_weather`**: Retrieves current weather conditions for a specified city.
- **`get_current_time`**: Retrieves the current date and time for a specified timezone.

The agent automatically selects the appropriate tools based on the user's query.

## Requirements

- Python 3.12+
- Google Gemini API key
- Tavily API key
- OpenWeatherMap API key
- [uv](https://docs.astral.sh/uv/)

## Installation

**1. Install uv**

On Linux or macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**2. Clone the repository**

```bash
git clone https://github.com/adityassarode/real-time-research-agent.git
cd real-time-research-agent
```

**3. Install dependencies**

```bash
uv sync
```

Alternatively, install using `requirements.txt`:

```bash
uv pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
WEATHER_API_KEY=your_openweathermap_api_key
```

`GOOGLE_API_KEY` is also supported by LangChain's Gemini integration. If both Gemini key variables are configured, check which one your application explicitly uses.

Get your API keys from:

- [Google AI Studio](https://aistudio.google.com/apikey)
- [Tavily](https://tavily.com/)
- [OpenWeatherMap](https://openweathermap.org/api)

## Usage

The agent supports three execution methods.

### Option 1: Run using Python

```bash
uv run main.py "I'm travelling to Goa. Check the current weather and tell me whether it is suitable for outdoor activities."
```

### Option 2: Run using the CLI command

```bash
uv run real-time-research-agent "I need to schedule a meeting with people in India, the UK, and the US. What time is it in each location right now?"
```

Alternatively, activate `.venv` and run the command directly:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows (Command Prompt / PowerShell)
.venv\Scripts\activate

real-time-research-agent "Find today's major AI news and check the current weather in Bengaluru."
```

### Option 3: Run the Streamlit application

```bash
uv run streamlit run app.py
```

Open the local URL displayed in your terminal to access the chat interface.

## Troubleshooting

**1. Missing or invalid API keys**

Verify that `.env` exists in the project root and sets valid values for `GEMINI_API_KEY`, `TAVILY_API_KEY`, and `WEATHER_API_KEY`.

**2. Invalid timezone**

Use a valid IANA timezone identifier, such as `Asia/Kolkata`, `America/New_York`, or `Europe/London`.

**3. Module not found**

Install the project dependencies again:

```bash
uv sync
```