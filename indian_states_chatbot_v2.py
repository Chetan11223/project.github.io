"""
Indian States Information Chatbot - Enhanced Version
Provides comprehensive information about Indian states with 8 detailed categories
"""

import json
from typing import Dict, List, Optional

# Comprehensive database with 8 categories of information
STATES_DATABASE = {}

def load_extended_data():
    """Load extended state data with 8 information categories"""
    data = {
        "Andhra Pradesh": {
            "type": "State",
            "neighbors": ["Telangana", "Odisha", "Karnataka", "Tamil Nadu", "Chhattisgarh"],
            "info": {
                "geography": "Andhra Pradesh has the longest coastline in India (974 km). Tirupati temple receives more visitors than Vatican and Mecca combined. The state is home to the world's largest banyan tree in Kadiri.",
                "festivals": "Major festivals include Ugadi (Telugu New Year), Sankranti, Dasara, and Brahmotsavam at Tirupati. The Deccan Festival showcases arts and culture. Lumbini Festival celebrates Buddhist heritage.",
                "crafts": "Famous for Kalamkari (hand-painted fabric art), Budithi Brassware, Etikoppaka wooden toys, Kondapalli toys, and Nirmal paintings. These traditional crafts are centuries old.",
                "dance": "Kuchipudi is the classical dance form originating from Krishna district. Other folk dances include Dappu, Tappeta Gullu, Veeranatyam, and Butta Bommalu (shadow puppetry dance).",
                "cuisine": "Renowned for spicy cuisine including Hyderabadi Biryani, Gongura Pachadi, Pulihora, Pesarattu, Gutti Vankaya, Boti Curry, and Pootharekulu sweet. Famous for pickles and chutneys.",
                "attire": "Women wear Pattu sarees (silk sarees) and Langa Voni. Men traditionally wear Pancha (dhoti) and Jubba. Gadwal and Pochampally sarees are world-famous handloom products.",
                "famous_for": "Famous for Tirupati Balaji Temple, IT industry in Visakhapatnam, Araku Valley coffee, Buddhist sites at Amaravati, beaches, and being India's largest rice producer.",
                "language": "Telugu is the official and primary language. English and Urdu are also widely spoken. Telugu is one of the classical languages of India with rich literary heritage."
            }
        },
        "Arunachal Pradesh": {
            "type": "State",
            "neighbors": ["Assam", "Nagaland", "China", "Myanmar", "Bhutan"],
            "info": {
                "geography": "Called 'Land of Rising Sun' as sunrise happens first here in India. Home to over 26 major tribes and 100 sub-tribes. Has more than 500 species of orchids.",
                "festivals": "Losar (Tibetan New Year), Mopin, Solung, Dree, Si-Donyi, and Reh festivals are celebrated. Each tribe has unique festivals celebrating harvest, nature, and ancestors.",
                "crafts": "Famous for Thangka paintings, wood carving, bamboo and cane craft, carpet weaving, and traditional masks. Monpa tribe creates beautiful Buddhist art and scroll paintings.",
                "dance": "Folk dances include Bardo Chham (masked dance), Aji Lamu, Pasi Kongki, Ponung, and Popir dance. Most dances are performed during festivals and rituals.",
                "cuisine": "Cuisine includes Thukpa, Momos, Apong (rice beer), Pika Pila, bamboo shoot dishes, Lukter, Ngatok, and various meat preparations. Food is simple and organic.",
                "attire": "Traditional attire includes colorful woven jackets, skirts with intricate designs. Sherdukpen women wear Chupa. Men wear tunics and wraparound garments called Tongpen.",
                "famous_for": "Famous for Tawang Monastery (largest in India), pristine natural beauty, biodiversity, tribal culture, Buddhist heritage, adventure tourism, and strategic border location.",
                "language": "No single dominant language - major languages include Nyishi, Adi, Galo, Apatani, and English. Hindi serves as lingua franca. Each tribe has distinct language."
            }
        }
    }
    
    # Convert to lowercase keys for easy matching
    return {k.lower(): {"name": k, **v} for k, v in data.items()}

STATES_DATABASE = load_extended_data()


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
        """Generate factual, concise response with all 8 categories"""
        state = self.states_db[state_key]
        info = state['info']
        
        response = f"**{state['name']}** ({state['type']})\n\n"
        
        response += f"📍 Geography & Facts:\n{info['geography']}\n\n"
        response += f"🎉 Festivals:\n{info['festivals']}\n\n"
        response += f"🎨 Traditional Crafts:\n{info['crafts']}\n\n"
        response += f"💃 Dance Forms:\n{info['dance']}\n\n"
        response += f"🍛 Cuisine:\n{info['cuisine']}\n\n"
        response += f"👗 Traditional Attire:\n{info['attire']}\n\n"
        response += f"⭐ Famous For:\n{info['famous_for']}\n\n"
        response += f"🗣️ Languages:\n{info['language']}\n\n"
        response += f"🗺️ Neighboring States/Countries: {', '.join(state['neighbors'])}"
        
        return response
    
    def get_conversational_response(self, state_key: str) -> str:
        """Generate creative, conversational response"""
        state = self.states_db[state_key]
        info = state['info']
        
        response = f"Ah, {state['name']}! What an incredible place! 🌟\n\n"
        
        response += f"Did you know? {info['geography']}\n\n"
        
        response += f"The festivals here are absolutely vibrant! {info['festivals']} "
        response += "Each celebration is a window into the soul of this beautiful region!\n\n"
        
        response += f"The artistic heritage is breathtaking. {info['crafts']} "
        response += "These aren't just crafts - they're living traditions passed down through generations!\n\n"
        
        response += f"And the food! 😋 {info['cuisine']} "
        response += "Every dish tells a story of the land and its people.\n\n"
        
        response += f"If you're planning to explore nearby, {state['name']} borders "
        response += f"{', '.join(state['neighbors'][:3])}. "
        response += "Each region offers its own unique experiences!"
        
        return response
    
    def get_category_info(self, state_key: str, category: str) -> str:
        """Get specific category information"""
        state = self.states_db[state_key]
        info = state['info']
        
        category_map = {
            "geography": "📍 Geography & Facts",
            "festivals": "🎉 Festivals",
            "crafts": "🎨 Traditional Crafts",
            "dance": "💃 Dance Forms",
            "cuisine": "🍛 Cuisine",
            "attire": "👗 Traditional Attire",
            "famous_for": "⭐ Famous For",
            "language": "🗣️ Languages"
        }
        
        if category in info:
            return f"**{state['name']}** - {category_map.get(category, category)}:\n\n{info[category]}"
        return f"Category '{category}' not found."
    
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
        response += f"Currently, I have detailed information about: {', '.join(available_states)}.\n\n"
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
    print("Enhanced Version with 8 Detailed Categories")
    print("=" * 60)
    print("\nCommands:")
    print("- Type a state name to get comprehensive information")
    print("- Type 'mode factual' or 'mode conversational' to switch modes")
    print("- Type 'quit' to exit\n")
    
    chatbot = IndianStatesChatbot(mode="factual")
    print(f"Current mode: {chatbot.mode}\n")
    print(f"Available states: {len(chatbot.states_db)}\n")
    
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
