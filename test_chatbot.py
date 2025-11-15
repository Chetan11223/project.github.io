"""
Test script for the chatbot
"""

from indian_states_chatbot import IndianStatesChatbot

# Create chatbot instance
chatbot = IndianStatesChatbot(mode="factual")

print("=" * 70)
print("Testing Indian States Chatbot")
print("=" * 70)
print(f"\nTotal states in database: {len(chatbot.states_db)}")
print(f"Current mode: {chatbot.mode}\n")

# Test with Andhra Pradesh
print("\n" + "=" * 70)
print("TEST 1: Andhra Pradesh (Factual Mode)")
print("=" * 70)
response = chatbot.get_response("Andhra Pradesh")
print(response)

# Switch to conversational mode
print("\n" + "=" * 70)
print("TEST 2: Arunachal Pradesh (Conversational Mode)")
print("=" * 70)
chatbot.switch_mode("conversational")
response = chatbot.get_response("Arunachal Pradesh")
print(response)

# Test unknown state
print("\n" + "=" * 70)
print("TEST 3: Unknown State")
print("=" * 70)
response = chatbot.get_response("Unknown State")
print(response)

print("\n" + "=" * 70)
print("All tests completed!")
print("=" * 70)
