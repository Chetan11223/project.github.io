"""
Indian States Information Chatbot
Provides information about Indian states including culture, crafts, food, and geography
Enhanced with 8 detailed categories per state
"""

import json
import os
from typing import Dict, List, Optional


def load_states_data():
    """Load states data from JSON file if available, otherwise use built-in data"""
    json_file = 'states_data.json'

    if os.path.exists(json_file):
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load {json_file}: {e}")
            print("Using built-in database...")

    # Return built-in database if JSON not found
    return None


# Try to load from JSON first
STATES_DATABASE_JSON = load_states_data()

# Database of Indian states and union territories
STATES_DATABASE = STATES_DATABASE_JSON if STATES_DATABASE_JSON else {
    "andhra pradesh": {
        "name": "Andhra Pradesh",
        "cultural_heritage": "Known for Kuchipudi dance, ancient temples, and rich Telugu culture",
        "famous_items": ["Kalamkari textiles", "Kondapalli toys", "Etikoppaka wooden toys", "Mangalagiri sarees"],
        "local_foods": ["Hyderabadi Biryani", "Gongura Pachadi", "Pesarattu", "Pulihora", "Pootharekulu"],
        "nearby_states": ["Telangana", "Karnataka", "Tamil Nadu", "Odisha", "Chhattisgarh"]
    },
    "arunachal pradesh": {
        "name": "Arunachal Pradesh",
        "cultural_heritage": "Land of rising sun with diverse tribal cultures, Buddhist monasteries, and pristine nature",
        "famous_items": ["Handloom textiles", "Bamboo crafts", "Tribal jewelry", "Carpets"],
        "local_foods": ["Thukpa", "Momos", "Apong (rice beer)", "Bamboo shoot curry", "Pika Pila"],
        "nearby_states": ["Assam", "Nagaland"]
    },
    "assam": {
        "name": "Assam",
        "cultural_heritage": "Famous for Bihu festival, tea gardens, one-horned rhinos, and Sattriya dance",
        "famous_items": ["Assam silk (Muga, Pat, Eri)", "Bamboo crafts", "Bell metal crafts", "Tea"],
        "local_foods": ["Assam Laksa", "Masor Tenga", "Pitha", "Duck curry", "Khar"],
        "nearby_states": ["Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram", "Meghalaya", "West Bengal"]
    },
    "bihar": {
        "name": "Bihar",
        "cultural_heritage": "Ancient land of Buddha and Mahavira with rich history, Madhubani art, and Chhath Puja",
        "famous_items": ["Madhubani paintings", "Sikki grass crafts", "Bhagalpuri silk", "Stone crafts"],
        "local_foods": ["Litti Chokha", "Sattu Paratha", "Khaja", "Thekua", "Chana Ghugni"],
        "nearby_states": ["Uttar Pradesh", "Jharkhand", "West Bengal"]
    },
    "chhattisgarh": {
        "name": "Chhattisgarh",
        "cultural_heritage": "Tribal heartland with ancient temples, folk dances, and rich mineral resources",
        "famous_items": ["Bell metal crafts", "Bamboo crafts", "Kosa silk", "Terracotta items"],
        "local_foods": ["Bafauri", "Petha", "Chila", "Aamat", "Farra"],
        "nearby_states": ["Madhya Pradesh", "Maharashtra", "Telangana", "Andhra Pradesh", "Odisha", "Jharkhand", "Uttar Pradesh"]
    },
    "goa": {
        "name": "Goa",
        "cultural_heritage": "Portuguese heritage with beautiful beaches, churches, carnival celebrations, and vibrant nightlife",
        "famous_items": ["Cashew products", "Handicrafts", "Azulejos tiles", "Shell crafts"],
        "local_foods": ["Fish Curry Rice", "Vindaloo", "Bebinca", "Xacuti", "Sorpotel"],
        "nearby_states": ["Maharashtra", "Karnataka"]
    },
    "gujarat": {
        "name": "Gujarat",
        "cultural_heritage": "Land of Gandhi with Garba dance, Rann of Kutch, and entrepreneurial spirit",
        "famous_items": ["Bandhani textiles", "Patola sarees", "Rogan art", "Kutchi embroidery"],
        "local_foods": ["Dhokla", "Thepla", "Khandvi", "Undhiyu", "Fafda"],
        "nearby_states": ["Rajasthan", "Madhya Pradesh", "Maharashtra"]
    },
    "haryana": {
        "name": "Haryana",
        "cultural_heritage": "Land of Mahabharata with strong agricultural traditions and wrestling culture",
        "famous_items": ["Phulkari embroidery", "Handloom textiles", "Pottery", "Durries"],
        "local_foods": ["Bajra Khichdi", "Kadhi Pakora", "Besan Masala Roti", "Singri ki Sabzi", "Methi Gajar"],
        "nearby_states": ["Punjab", "Himachal Pradesh", "Uttarakhand", "Uttar Pradesh", "Rajasthan", "Delhi"]
    },
    "himachal pradesh": {
        "name": "Himachal Pradesh",
        "cultural_heritage": "Mountain state with Buddhist monasteries, hill stations, and adventure tourism",
        "famous_items": ["Kullu shawls", "Chamba rumals", "Himachali caps", "Wooden crafts"],
        "local_foods": ["Dham", "Siddu", "Chha Gosht", "Babru", "Aktori"],
        "nearby_states": ["Jammu and Kashmir", "Ladakh", "Punjab", "Haryana", "Uttarakhand"]
    },
    "jharkhand": {
        "name": "Jharkhand",
        "cultural_heritage": "Tribal state with waterfalls, forests, and rich mineral resources",
        "famous_items": ["Tribal jewelry", "Dokra art", "Paitkar paintings", "Bamboo crafts"],
        "local_foods": ["Litti Chokha", "Dhuska", "Rugra", "Chilka Roti", "Pittha"],
        "nearby_states": ["Bihar", "Uttar Pradesh", "Chhattisgarh", "Odisha", "West Bengal"]
    },
    "karnataka": {
        "name": "Karnataka",
        "cultural_heritage": "IT hub with ancient temples, Carnatic music, Yakshagana dance, and coffee plantations",
        "famous_items": ["Mysore silk", "Sandalwood products", "Channapatna toys", "Bidriware"],
        "local_foods": ["Bisi Bele Bath", "Mysore Pak", "Ragi Mudde", "Neer Dosa", "Jolada Rotti"],
        "nearby_states": ["Goa", "Maharashtra", "Telangana", "Andhra Pradesh", "Tamil Nadu", "Kerala"]
    },
    "kerala": {
        "name": "Kerala",
        "cultural_heritage": "Known as 'God's Own Country' with Kathakali dance, Ayurveda, and backwater tourism",
        "famous_items": ["Kasavu sarees", "Aranmula mirrors", "Coir products", "Spices"],
        "local_foods": ["Sadya", "Appam with Stew", "Puttu", "Fish Molee", "Banana Chips"],
        "nearby_states": ["Tamil Nadu", "Karnataka"]
    },
    "madhya pradesh": {
        "name": "Madhya Pradesh",
        "cultural_heritage": "Heart of India with Khajuraho temples, tiger reserves, and tribal culture",
        "famous_items": ["Chanderi sarees", "Maheshwari sarees", "Gond art", "Bagh prints"],
        "local_foods": ["Poha", "Bhutte ka Kees", "Dal Bafla", "Mawa Bati", "Chakki ki Shaak"],
        "nearby_states": ["Uttar Pradesh", "Chhattisgarh", "Maharashtra", "Gujarat", "Rajasthan"]
    },
    "maharashtra": {
        "name": "Maharashtra",
        "cultural_heritage": "Rich Marathi culture with historical forts, Warli art, and vibrant festivals like Ganesh Chaturthi",
        "famous_items": ["Paithani sarees", "Kolhapuri chappals", "Warli paintings", "Bidriware"],
        "local_foods": ["Vada Pav", "Pav Bhaji", "Puran Poli", "Misal Pav", "Modak"],
        "nearby_states": ["Gujarat", "Madhya Pradesh", "Chhattisgarh", "Telangana", "Karnataka", "Goa"]
    },
    "manipur": {
        "name": "Manipur",
        "cultural_heritage": "Jewel of India with Manipuri dance, Sangai deer, and floating Loktak Lake",
        "famous_items": ["Handloom textiles", "Bamboo crafts", "Pottery", "Kauna crafts"],
        "local_foods": ["Eromba", "Singju", "Chamthong", "Nga Thongba", "Chak-hao Kheer"],
        "nearby_states": ["Nagaland", "Mizoram", "Assam"]
    },
    "meghalaya": {
        "name": "Meghalaya",
        "cultural_heritage": "Abode of clouds with living root bridges, matrilineal society, and wettest place on Earth",
        "famous_items": ["Bamboo crafts", "Cane products", "Traditional shawls", "Handloom textiles"],
        "local_foods": ["Jadoh", "Dohneiiong", "Tungrymbai", "Nakham Bitchi", "Pumaloi"],
        "nearby_states": ["Assam"]
    },
    "mizoram": {
        "name": "Mizoram",
        "cultural_heritage": "Land of blue mountains with vibrant tribal culture, bamboo dance, and high literacy",
        "famous_items": ["Handloom textiles", "Bamboo crafts", "Puan (traditional cloth)", "Cane furniture"],
        "local_foods": ["Bai", "Vawksa Rep", "Sawhchiar", "Koat Pitha", "Misa Mach Poora"],
        "nearby_states": ["Assam", "Manipur", "Tripura"]
    },
    "nagaland": {
        "name": "Nagaland",
        "cultural_heritage": "Land of festivals with diverse Naga tribes, Hornbill Festival, and warrior traditions",
        "famous_items": ["Naga shawls", "Bamboo crafts", "Wood carvings", "Tribal jewelry"],
        "local_foods": ["Smoked pork", "Axone (fermented soybean)", "Bamboo shoot curry", "Galho", "Anishi"],
        "nearby_states": ["Arunachal Pradesh", "Assam", "Manipur"]
    },
    "odisha": {
        "name": "Odisha",
        "cultural_heritage": "Land of Jagannath with Odissi dance, ancient temples, and tribal heritage",
        "famous_items": ["Sambalpuri sarees", "Pattachitra paintings", "Silver filigree", "Stone carvings"],
        "local_foods": ["Dalma", "Pakhala Bhata", "Chhena Poda", "Rasagola", "Machha Besara"],
        "nearby_states": ["West Bengal", "Jharkhand", "Chhattisgarh", "Andhra Pradesh"]
    },
    "punjab": {
        "name": "Punjab",
        "cultural_heritage": "Land of five rivers with vibrant Bhangra, Giddha dance, and Golden Temple",
        "famous_items": ["Phulkari embroidery", "Punjabi juttis", "Handicrafts", "Paranda"],
        "local_foods": ["Sarson da Saag with Makki di Roti", "Butter Chicken", "Chole Bhature", "Lassi", "Amritsari Kulcha"],
        "nearby_states": ["Jammu and Kashmir", "Himachal Pradesh", "Haryana", "Rajasthan"]
    },
    "rajasthan": {
        "name": "Rajasthan",
        "cultural_heritage": "Land of kings with majestic forts, palaces, folk music, and colorful festivals",
        "famous_items": ["Bandhani textiles", "Blue pottery", "Miniature paintings", "Jewelry"],
        "local_foods": ["Dal Baati Churma", "Laal Maas", "Ghevar", "Pyaaz Kachori", "Ker Sangri"],
        "nearby_states": ["Punjab", "Haryana", "Uttar Pradesh", "Madhya Pradesh", "Gujarat"]
    },
    "sikkim": {
        "name": "Sikkim",
        "cultural_heritage": "Himalayan state with Buddhist monasteries, organic farming, and Kanchenjunga views",
        "famous_items": ["Thangka paintings", "Handloom carpets", "Bamboo crafts", "Wooden masks"],
        "local_foods": ["Momos", "Thukpa", "Gundruk", "Phagshapa", "Sel Roti"],
        "nearby_states": ["West Bengal"]
    },
    "tamil nadu": {
        "name": "Tamil Nadu",
        "cultural_heritage": "Ancient Dravidian culture with Bharatanatyam dance, magnificent temples, and classical music",
        "famous_items": ["Kanchipuram silk", "Tanjore paintings", "Bronze sculptures", "Stone carvings"],
        "local_foods": ["Idli Sambar", "Dosa", "Chettinad Chicken", "Pongal", "Filter Coffee"],
        "nearby_states": ["Kerala", "Karnataka", "Andhra Pradesh"]
    },
    "telangana": {
        "name": "Telangana",
        "cultural_heritage": "Youngest state with Hyderabad's Nizami culture, IT industry, and rich history",
        "famous_items": ["Pochampally ikat", "Bidriware", "Nirmal paintings", "Pembarthi metal crafts"],
        "local_foods": ["Hyderabadi Biryani", "Haleem", "Sarva Pindi", "Jonna Rotte", "Qubani ka Meetha"],
        "nearby_states": ["Maharashtra", "Chhattisgarh", "Karnataka", "Andhra Pradesh"]
    },
    "tripura": {
        "name": "Tripura",
        "cultural_heritage": "Land of diverse tribes with bamboo handicrafts and royal palaces",
        "famous_items": ["Bamboo crafts", "Cane products", "Handloom textiles", "Tribal jewelry"],
        "local_foods": ["Mui Borok", "Gudok", "Wahan Mosdeng", "Chakhwi", "Berma"],
        "nearby_states": ["Assam", "Mizoram"]
    },
    "uttar pradesh": {
        "name": "Uttar Pradesh",
        "cultural_heritage": "Most populous state with Taj Mahal, Varanasi ghats, and rich Mughal heritage",
        "famous_items": ["Chikankari embroidery", "Banarasi silk", "Brass work", "Carpet weaving"],
        "local_foods": ["Kebabs", "Biryani", "Petha", "Chaat", "Malaiyo"],
        "nearby_states": ["Uttarakhand", "Himachal Pradesh", "Haryana", "Rajasthan", "Madhya Pradesh", "Chhattisgarh", "Jharkhand", "Bihar", "Delhi"]
    },
    "uttarakhand": {
        "name": "Uttarakhand",
        "cultural_heritage": "Dev Bhoomi (Land of Gods) with Char Dham, yoga capital Rishikesh, and Himalayan beauty",
        "famous_items": ["Woolen shawls", "Wood carvings", "Aipan art", "Ringal crafts"],
        "local_foods": ["Kafuli", "Bhatt ki Churkani", "Bal Mithai", "Singodi", "Aloo ke Gutke"],
        "nearby_states": ["Himachal Pradesh", "Haryana", "Uttar Pradesh"]
    },
    "west bengal": {
        "name": "West Bengal",
        "cultural_heritage": "Rich Bengali culture with Durga Puja, Rabindra Sangeet, and literary traditions",
        "famous_items": ["Tant sarees", "Terracotta crafts", "Dokra art", "Baluchari sarees"],
        "local_foods": ["Rosogolla", "Mishti Doi", "Machher Jhol", "Kosha Mangsho", "Sandesh"],
        "nearby_states": ["Bihar", "Jharkhand", "Odisha", "Sikkim", "Assam"]
    },
    "andaman and nicobar islands": {
        "name": "Andaman and Nicobar Islands",
        "cultural_heritage": "Tropical paradise with pristine beaches, coral reefs, and indigenous tribes",
        "famous_items": ["Shell crafts", "Wood carvings", "Coconut products", "Handicrafts"],
        "local_foods": ["Fish Curry", "Coconut Prawn Curry", "Amritsari Kulcha", "Grilled Lobster", "Tropical fruits"],
        "nearby_states": []
    },
    "chandigarh": {
        "name": "Chandigarh",
        "cultural_heritage": "Planned city by Le Corbusier with Rock Garden, modern architecture, and high living standards",
        "famous_items": ["Rock Garden sculptures", "Modern art", "Handicrafts"],
        "local_foods": ["Chole Bhature", "Butter Chicken", "Rajma Chawal", "Lassi", "Tandoori items"],
        "nearby_states": ["Punjab", "Haryana"]
    },
    "dadra and nagar haveli and daman and diu": {
        "name": "Dadra and Nagar Haveli and Daman and Diu",
        "cultural_heritage": "Former Portuguese territories with beaches, forts, and tribal culture",
        "famous_items": ["Handicrafts", "Tribal art", "Bamboo products"],
        "local_foods": ["Seafood", "Papri Chaat", "Khaman", "Portuguese-influenced dishes"],
        "nearby_states": ["Gujarat", "Maharashtra"]
    },
    "delhi": {
        "name": "Delhi",
        "cultural_heritage": "Capital of India with Mughal monuments, diverse culture, and political center",
        "famous_items": ["Handicrafts", "Textiles", "Jewelry", "Miniature paintings"],
        "local_foods": ["Chole Bhature", "Butter Chicken", "Paranthas", "Chaat", "Kebabs"],
        "nearby_states": ["Haryana", "Uttar Pradesh"]
    },
    "jammu and kashmir": {
        "name": "Jammu and Kashmir",
        "cultural_heritage": "Paradise on Earth with Dal Lake, houseboats, Sufi music, and handicrafts",
        "famous_items": ["Pashmina shawls", "Kashmiri carpets", "Papier-mâché", "Walnut wood carvings"],
        "local_foods": ["Rogan Josh", "Yakhni", "Dum Aloo", "Kahwa", "Modur Pulav"],
        "nearby_states": ["Ladakh", "Himachal Pradesh", "Punjab"]
    },
    "ladakh": {
        "name": "Ladakh",
        "cultural_heritage": "Cold desert with Buddhist monasteries, high-altitude lakes, and adventure tourism",
        "famous_items": ["Pashmina", "Thangka paintings", "Carpets", "Apricot products"],
        "local_foods": ["Thukpa", "Momos", "Skyu", "Butter Tea", "Tingmo"],
        "nearby_states": ["Jammu and Kashmir", "Himachal Pradesh"]
    },
    "lakshadweep": {
        "name": "Lakshadweep",
        "cultural_heritage": "Coral islands with pristine lagoons, water sports, and unique island culture",
        "famous_items": ["Coir products", "Shell crafts", "Coconut products"],
        "local_foods": ["Tuna dishes", "Octopus fry", "Coconut-based curries", "Mas huni", "Tropical fruits"],
        "nearby_states": []
    },
    "puducherry": {
        "name": "Puducherry",
        "cultural_heritage": "French colonial heritage with beaches, Auroville, and unique Indo-French culture",
        "famous_items": ["Handicrafts", "Pottery", "Handmade paper", "Incense"],
        "local_foods": ["French cuisine", "Seafood", "Dosa", "Biryani", "Croissants"],
        "nearby_states": ["Tamil Nadu"]
    }
}


class IndianStatesChatbot:
    def __init__(self, mode: str = "factual"):
        """
        Initialize chatbot with response mode
        mode: 'factual' or 'conversational'
        """
        self.mode = mode
        self.states_db = STATES_DATABASE

    def normalize_state_name(self, state_input: str) -> Optional[str]:
        """Normalize user input to match database keys"""
        state_lower = state_input.lower().strip()
        if state_lower in self.states_db:
            return state_lower
        return None

    def get_factual_response(self, state_key: str) -> str:
        """Generate factual, concise response"""
        state = self.states_db[state_key]

        # Check if using new format with 8 categories
        if 'info' in state and isinstance(state['info'], dict):
            info = state['info']
            response = f"**{state['name']}** ({state.get('type', 'State')})\n\n"

            if 'geography' in info:
                response += f"📍 Geography & Facts:\n{info['geography']}\n\n"
            if 'festivals' in info:
                response += f"🎉 Festivals:\n{info['festivals']}\n\n"
            if 'crafts' in info:
                response += f"🎨 Traditional Crafts:\n{info['crafts']}\n\n"
            if 'dance' in info:
                response += f"💃 Dance Forms:\n{info['dance']}\n\n"
            if 'cuisine' in info:
                response += f"🍛 Cuisine:\n{info['cuisine']}\n\n"
            if 'attire' in info:
                response += f"👗 Traditional Attire:\n{info['attire']}\n\n"
            if 'famous_for' in info:
                response += f"⭐ Famous For:\n{info['famous_for']}\n\n"
            if 'language' in info:
                response += f"🗣️ Languages:\n{info['language']}\n\n"

            if 'neighbors' in state and state['neighbors']:
                response += f"🗺️ Neighboring States/Countries: {', '.join(state['neighbors'])}"
        else:
            # Old format fallback
            response = f"**{state['name']}**\n\n"
            response += f"Cultural Heritage: {state.get('cultural_heritage', 'N/A')}\n\n"
            response += f"Famous Items: {', '.join(state.get('famous_items', []))}\n\n"
            response += f"Local Foods: {', '.join(state.get('local_foods', []))}\n\n"
            response += f"Nearby States: {', '.join(state.get('nearby_states', []))}"

        return response

    def get_conversational_response(self, state_key: str) -> str:
        """Generate creative, conversational response"""
        state = self.states_db[state_key]

        response = f"Ah, {state['name']}! What a wonderful place to explore! 🌟\n\n"

        # Check if using new format with 8 categories
        if 'info' in state and isinstance(state['info'], dict):
            info = state['info']

            if 'geography' in info:
                response += f"Did you know? {info['geography']}\n\n"

            if 'festivals' in info:
                response += f"The festivals here are absolutely vibrant! {info['festivals']} "
                response += "Each celebration is a window into the soul of this beautiful region!\n\n"

            if 'crafts' in info:
                response += f"The artistic heritage is breathtaking. {info['crafts']} "
                response += "These aren't just crafts - they're living traditions!\n\n"

            if 'cuisine' in info:
                response += f"And the food! 😋 {info['cuisine']} "
                response += "Every dish tells a story of the land and its people.\n\n"

            if 'neighbors' in state and state['neighbors']:
                response += f"If you're planning to explore nearby, {state['name']} borders "
                response += f"{', '.join(state['neighbors'][:3])}. "
                response += "Each region offers its own unique experiences!"
        else:
            # Old format fallback
            response += f"Let me tell you about its rich tapestry of culture. {state.get('cultural_heritage', '')} "
            response += "It's truly a feast for the senses!\n\n"

            if state.get('famous_items'):
                response += f"When you visit, don't miss out on the famous {state['famous_items'][0]}. "
                response += f"The craftsmanship here is absolutely stunning!\n\n"

            if state.get('local_foods'):
                response += f"Now, let's talk food! 😋 You absolutely must try {state['local_foods'][0]}. "
                response += "Your taste buds will thank you!\n\n"

            if state.get('nearby_states'):
                response += f"If you're planning to explore the region, {state['name']} shares borders with "
                response += f"{', '.join(state['nearby_states'][:3])}. "
                response += "Each neighboring state has its own unique charm worth discovering!"

        return response

    def get_response(self, user_input: str) -> str:
        """Main method to get chatbot response"""
        state_key = self.normalize_state_name(user_input)

        if not state_key:
            return self.handle_unclear_input(user_input)

        if self.mode == "factual":
            return self.get_factual_response(state_key)
        else:
            return self.get_conversational_response(state_key)

    def handle_unclear_input(self, user_input: str) -> str:
        """Handle ambiguous or unknown inputs"""
        available_states = [state['name'] for state in self.states_db.values()]

        response = f"I'm not sure which state you're referring to. "
        response += f"Currently, I have information about: {', '.join(available_states)}.\n\n"
        response += "Could you please specify one of these states?"

        return response

    def switch_mode(self, new_mode: str):
        """Switch between factual and conversational modes"""
        if new_mode in ["factual", "conversational"]:
            self.mode = new_mode
            return f"Mode switched to {new_mode}"
        return "Invalid mode. Choose 'factual' or 'conversational'"


def main():
    """Simple CLI interface for the chatbot"""
    print("=" * 60)
    print("Welcome to Indian States Information Chatbot!")
    print("=" * 60)
    print("\nCommands:")
    print("- Type a state name to get information")
    print("- Type 'mode factual' or 'mode conversational' to switch modes")
    print("- Type 'quit' to exit\n")

    chatbot = IndianStatesChatbot(mode="factual")
    print(f"Current mode: {chatbot.mode}\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            print("Thank you for using the chatbot! Goodbye! 🙏")
            break

        if user_input.lower().startswith("mode "):
            mode = user_input.split()[1]
            print(chatbot.switch_mode(mode))
            continue

        response = chatbot.get_response(user_input)
        print(f"\nChatbot:\n{response}\n")


if __name__ == "__main__":
    main()
