# Setup Instructions for Complete States Data

## Current Status
✅ System is configured to load extended 8-category data format
✅ 2 sample states loaded (Andhra Pradesh, Arunachal Pradesh)
⏳ Need to add remaining 34 states/UTs

## How to Add All States Data

### Step 1: Update raw_states_data.json
Open `raw_states_data.json` and replace its contents with your complete JSON data containing all 36 states/UTs.

The format should be:
```json
{
  "data": [
    {
      "state_id": 1,
      "state_name": "Andhra Pradesh",
      "type": "State",
      "neighbors": ["Telangana", "Odisha", ...],
      "info": {
        "1": "Geography info...",
        "2": "Festivals info...",
        "3": "Crafts info...",
        "4": "Dance info...",
        "5": "Cuisine info...",
        "6": "Attire info...",
        "7": "Famous for info...",
        "8": "Language info..."
      }
    },
    ... (all 36 states)
  ]
}
```

### Step 2: Run the Import Script
```bash
python3 import_states_data.py
```

This will:
- Read `raw_states_data.json`
- Transform the numbered categories (1-8) to named categories
- Generate `states_data.json` in the correct format
- The chatbot will automatically load this file

### Step 3: Restart the Flask App
The Flask server will automatically reload and use the new data.

## Data Categories Mapping

The 8 numbered categories are mapped as follows:
- **1** → `geography` - Geographic facts and unique features
- **2** → `festivals` - Major festivals and celebrations
- **3** → `crafts` - Traditional crafts and handicrafts
- **4** → `dance` - Dance forms and performing arts
- **5** → `cuisine` - Local foods and culinary traditions
- **6** → `attire` - Traditional clothing and dress
- **7** → `famous_for` - What the state is famous for
- **8** → `language` - Languages spoken

## Testing

After adding all states, test the chatbot:

### CLI Version:
```bash
python3 indian_states_chatbot.py
```

### Web Version:
The Flask app is already running at http://127.0.0.1:5000

Try asking about any state to see the comprehensive 8-category information!

## States to Add

You need to add these remaining states/UTs (34 more):
- Assam
- Bihar
- Chhattisgarh
- Goa
- Gujarat
- Haryana
- Himachal Pradesh
- Jharkhand
- Karnataka
- Kerala
- Madhya Pradesh
- Maharashtra
- Manipur
- Meghalaya
- Mizoram
- Nagaland
- Odisha
- Punjab
- Rajasthan
- Sikkim
- Tamil Nadu
- Telangana
- Tripura
- Uttar Pradesh
- Uttarakhand
- West Bengal
- Andaman and Nicobar Islands
- Chandigarh
- Dadra and Nagar Haveli and Daman and Diu
- Delhi
- Jammu and Kashmir
- Ladakh
- Lakshadweep
- Puducherry
