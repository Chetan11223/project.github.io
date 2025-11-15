"""
Indian States Information Chatbot - Complete Version
Integrates all data from state_info.json, state_neighbour.json, and topics.json
"""

import json
import os
from typing import Dict, List, Optional


class IndianStatesChatbot:
    def __init__(self, mode: str = "factual"):
        """
        Initialize chatbot with response mode
        mode: 'factual' or 'conversational'
        """
        self.mode = mode
        self.states_db = {}
        self.topics = {}
        self.load_all_data()
    
    def load_all_data(self):
        """Load data from all JSON files"""
        # Load state info
        with open('templates/state_info.json', 'r', encoding='utf-8') as f:
            state_info_data = json.load(f)
        
        # Load topics
        with open('templates/topics.json', 'r', encoding='utf-8') as f:
            topics_data = json.load(f)
            self.topics = topics_data['topics']
        
        # Transform and store data
        for state in state_info_data['data']:
            state_name = state['state_name']
            state_key = state_name.lower()
            
            # Transform numbered info to named categories
            info_transformed = {
                'geography': state['info']['1'],
                'festivals': state['info']['2'],
                'crafts': state['info']['3'],
                'dance': state['info']['4'],
                'cuisine': state['info']['5'],
                'attire': state['info']['6'],
                'famous_for': state['info']['7'],
                'language': state['info']['8']
            }
            
            self.states_db[state_key] = {
                'name': state_name,
                'type': state['type'],
                'neighbors': state['neighbors'],
                'info': info_transformed
            }
    
    def normalize_state_name(self, state_input: str) -> Optional[str]:
        """Normalize user input to match database keys"""
        state_lower = state_input.lower().strip()
        if state_lower in self.states_db:
            return state_lower
        
        # Try partial matching
        for key in self.states_db.keys():
            if state_lower in key or key in state_lower:
                return key
        
        return None
    
    def get_factual_response(self, state_key: str) -> str:
        """Generate factual, concise response with all 8 categories"""
        state = self.states_db[state_key]
        info = state['info']
        
        response = f"**{state['name']}** ({state['type']})\n\n"
        
        response += f"📍 {self.topics['1']}:\n{info['geography']}\n\n"
        response += f"🎉 {self.topics['2']}:\n{info['festivals']}\n\n"
        response += f"🎨 {self.topics['3']}:\n{info['crafts']}\n\n"
        response += f"💃 {self.topics['4']}:\n{info['dance']}\n\n"
        response += f"🍛 {self.topics['5']}:\n{info['cuisine']}\n\n"
        response += f"👗 {self.topics['6']}:\n{info['attire']}\n\n"
        response += f"⭐ {self.topics['7']}:\n{info['famous_for']}\n\n"
        response += f"🗣️ {self.topics['8']}:\n{info['language']}\n\n"
        
        if state['neighbors']:
            response += f"🗺️ Neighboring States/Countries: {', '.join(state['neighbors'])}"
        
        return response
    
    def get_conversational_response(self, state_key: str) -> str:
        """Generate creative, conversational response"""
        state = self.states_db[state_key]
        info = state['info']
        
        response = f"Ah, {state['name']}! What an incredible place! 🌟\n\n"
        
        response += f"✨ Did you know? {info['geography']}\n\n"
        
        response += f"🎊 The festivals here are absolutely vibrant! {info['festivals']} "
        response += "Each celebration is a window into the soul of this beautiful region!\n\n"
        
        response += f"🎨 The artistic heritage is breathtaking! {info['crafts']} "
        response += "These aren't just crafts - they're living traditions passed down through generations!\n\n"
        
        response += f"💃 When it comes to dance, {info['dance']} "
        response += "The rhythm and grace are mesmerizing!\n\n"
        
        response += f"🍽️ And the food! Oh, the food! {info['cuisine']} "
        response += "Every dish tells a story of the land and its people. Your taste buds are in for a treat!\n\n"
        
        response += f"👘 The traditional attire is stunning! {info['attire']} "
        response += "The colors and designs reflect the rich cultural tapestry.\n\n"
        
        if state['neighbors']:
            response += f"🗺️ If you're planning to explore nearby, {state['name']} borders "
            response += f"{', '.join(state['neighbors'][:3])}. "
            response += "Each region offers its own unique experiences!"
        
        return response
    
    def get_category_info(self, state_key: str, category: str) -> str:
        """Get specific category information"""
        state = self.states_db[state_key]
        info = state['info']
        
        category_map = {
            'geography': ('📍', self.topics['1']),
            'festivals': ('🎉', self.topics['2']),
            'crafts': ('🎨', self.topics['3']),
            'dance': ('💃', self.topics['4']),
            'cuisine': ('🍛', self.topics['5']),
            'attire': ('👗', self.topics['6']),
            'famous_for': ('⭐', self.topics['7']),
            'language': ('🗣️', self.topics['8'])
        }
        
        if category in info:
            emoji, topic_name = category_map.get(category, ('', category))
            return f"**{state['name']}** - {emoji} {topic_name}:\n\n{info[category]}"
        return f"Category '{category}' not found."
    
    def get_response(self, user_input: str) -> str:
        """Main method to get chatbot response"""
        # Check if asking for specific category
        category_keywords = {
            'festival': 'festivals',
            'food': 'cuisine',
            'cuisine': 'cuisine',
            'dance': 'dance',
            'craft': 'crafts',
            'art': 'crafts',
            'language': 'language',
            'dress': 'attire',
            'attire': 'attire',
            'cloth': 'attire',
            'famous': 'famous_for',
            'geography': 'geography',
            'fact': 'geography'
        }
        
        # Try to extract state name and category
        user_lower = user_input.lower()
        detected_category = None
        
        for keyword, category in category_keywords.items():
            if keyword in user_lower:
                detected_category = category
                break
        
        # Find state name
        state_key = self.normalize_state_name(user_input)
        
        if not state_key:
            return self.handle_unclear_input(user_input)
        
        # If specific category requested, return that
        if detected_category:
            return self.get_category_info(state_key, detected_category)
        
        # Otherwise return full response based on mode
        if self.mode == "factual":
            return self.get_factual_response(state_key)
        else:
            return self.get_conversational_response(state_key)
    
    def handle_unclear_input(self, user_input: str) -> str:
        """Handle ambiguous or unknown inputs"""
        # Show some example states
        example_states = list(self.states_db.values())[:10]
        state_names = [s['name'] for s in example_states]
        
        response = f"I'm not sure which state you're referring to. "
        response += f"I have detailed information about all {len(self.states_db)} Indian states and union territories.\n\n"
        response += f"Here are some examples: {', '.join(state_names)}...\n\n"
        response += "Could you please specify a state name?"
        
        return response
    
    def switch_mode(self, new_mode: str):
        """Switch between factual and conversational modes"""
        if new_mode in ["factual", "conversational"]:
            self.mode = new_mode
            return f"Mode switched to {new_mode}"
        return "Invalid mode. Choose 'factual' or 'conversational'"
    
    def list_all_states(self) -> str:
        """List all available states"""
        states_list = sorted([state['name'] for state in self.states_db.values()])
        
        states_count = len([s for s in self.states_db.values() if s['type'] == 'State'])
        ut_count = len([s for s in self.states_db.values() if s['type'] == 'Union Territory'])
        
        response = f"📍 **All Indian States and Union Territories** ({len(states_list)} total)\n\n"
        response += f"**States ({states_count}):**\n"
        
        states = [s['name'] for s in self.states_db.values() if s['type'] == 'State']
        response += ', '.join(sorted(states)) + "\n\n"
        
        response += f"**Union Territories ({ut_count}):**\n"
        uts = [s['name'] for s in self.states_db.values() if s['type'] == 'Union Territory']
        response += ', '.join(sorted(uts))
        
        return response


def main():
    """Simple CLI interface for the chatbot"""
    print("=" * 70)
    print("🇮🇳 Welcome to Indian States Information Chatbot! 🇮🇳")
    print("=" * 70)
    print("\nCommands:")
    print("- Type a state name to get comprehensive information")
    print("- Type 'list' to see all available states")
    print("- Type 'mode factual' or 'mode conversational' to switch modes")
    print("- Ask specific questions like 'Kerala food' or 'Punjab dance'")
    print("- Type 'quit' to exit\n")
    
    chatbot = IndianStatesChatbot(mode="factual")
    print(f"✅ Loaded {len(chatbot.states_db)} states and union territories")
    print(f"📊 Current mode: {chatbot.mode}\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() == "quit":
            print("Thank you for using the chatbot! Namaste! 🙏")
            break
        
        if user_input.lower() == "list":
            print(f"\n{chatbot.list_all_states()}\n")
            continue
        
        if user_input.lower().startswith("mode "):
            mode = user_input.split()[1]
            print(chatbot.switch_mode(mode))
            continue
        
        if not user_input:
            continue
        
        response = chatbot.get_response(user_input)
        print(f"\nChatbot:\n{response}\n")


if __name__ == "__main__":
    main()
