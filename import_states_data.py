"""
Import and transform the complete states data
Paste your complete JSON data here and run this script
"""

import json

# Paste your complete data here (the entire JSON object with all 36 states)
# Format: {"data": [{"state_id": 1, "state_name": "...", ...}, ...]}

def import_and_transform_data(raw_json_file="raw_states_data.json", output_file="states_data.json"):
    """
    Import raw data and transform it to chatbot format
    """
    # Category mapping
    category_names = {
        "1": "geography",
        "2": "festivals",
        "3": "crafts",
        "4": "dance",
        "5": "cuisine",
        "6": "attire",
        "7": "famous_for",
        "8": "language"
    }
    
    try:
        # Read raw data
        with open(raw_json_file, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        
        # Transform data structure
        transformed_data = {}
        
        for state in raw_data["data"]:
            state_name = state["state_name"]
            
            # Transform info from numbered keys to named keys
            info_transformed = {}
            for num_key, text in state["info"].items():
                category_key = category_names.get(num_key, num_key)
                info_transformed[category_key] = text
            
            transformed_data[state_name.lower()] = {
                "name": state_name,
                "type": state["type"],
                "neighbors": state["neighbors"],
                "info": info_transformed
            }
        
        # Save to JSON file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(transformed_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Successfully transformed {len(transformed_data)} states/UTs")
        print(f"\nStates included:")
        for state in sorted([v['name'] for v in transformed_data.values()]):
            print(f"  - {state}")
        
        return transformed_data
        
    except FileNotFoundError:
        print(f"❌ Error: {raw_json_file} not found")
        print("\nPlease create a file named 'raw_states_data.json' with your complete data")
        print("Format: {\"data\": [{\"state_id\": 1, \"state_name\": \"...\", ...}, ...]}")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


if __name__ == "__main__":
    import_and_transform_data()
