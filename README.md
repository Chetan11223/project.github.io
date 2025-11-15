# Indian States Information Chatbot

A friendly chatbot that provides comprehensive information about Indian states including cultural heritage, famous crafts, local foods, and geographical context.

## Features

- **Two Response Modes:**
  - **Factual Mode**: Concise, structured information from database
  - **Conversational Mode**: Creative, engaging AI-powered responses

- **Information Provided:**
  - Cultural heritage and traditions
  - Famous items and crafts
  - Popular local foods
  - Nearby states for geographical context

- **User-Friendly Interface:**
  - Clean web interface
  - Easy mode switching
  - Real-time chat experience

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### CLI Version
Run the command-line interface:
```bash
python indian_states_chatbot.py
```

### Web Version
Start the Flask web application:
```bash
python app.py
```

Then open your browser and navigate to `http://localhost:5000`

## Available States

Currently includes information about:
- Maharashtra
- Kerala
- Rajasthan
- West Bengal
- Punjab

## Extending the Database

To add more states, edit the `STATES_DATABASE` dictionary in `indian_states_chatbot.py`:

```python
"state_name": {
    "name": "State Name",
    "cultural_heritage": "Description...",
    "famous_items": ["item1", "item2"],
    "local_foods": ["food1", "food2"],
    "nearby_states": ["state1", "state2"]
}
```
