"""
Script to generate complete states database from provided data
Run this to create the full states_data.json file
"""

import json

# Your provided data structure
raw_data = {"data": [{"state_id": 1,"state_name": "Andhra Pradesh","type": "State","neighbors": ["Telangana", "Odisha", "Karnataka", "Tamil Nadu", "Chhattisgarh"],"info": {"1": "Andhra Pradesh has the longest coastline in India (974 km). Tirupati temple receives more visitors than Vatican and Mecca combined. The state is home to the world's largest banyan tree in Kadiri.","2": "Major festivals include Ugadi (Telugu New Year), Sankranti, Dasara, and Brahmotsavam at Tirupati. The Deccan Festival showcases arts and culture. Lumbini Festival celebrates Buddhist heritage.","3": "Famous for Kalamkari (hand-painted fabric art), Budithi Brassware, Etikoppaka wooden toys, Kondapalli toys, and Nirmal paintings. These traditional crafts are centuries old.","4": "Kuchipudi is the classical dance form originating from Krishna district. Other folk dances include Dappu, Tappeta Gullu, Veeranatyam, and Butta Bommalu (shadow puppetry dance).","5": "Renowned for spicy cuisine including Hyderabadi Biryani, Gongura Pachadi, Pulihora, Pesarattu, Gutti Vankaya, Boti Curry, and Pootharekulu sweet. Famous for pickles and chutneys.","6": "Women wear Pattu sarees (silk sarees) and Langa Voni. Men traditionally wear Pancha (dhoti) and Jubba. Gadwal and Pochampally sarees are world-famous handloom products.","7": "Famous for Tirupati Balaji Temple, IT industry in Visakhapatnam, Araku Valley coffee, Buddhist sites at Amaravati, beaches, and being India's largest rice producer.","8": "Telugu is the official and primary language. English and Urdu are also widely spoken. Telugu is one of the classical languages of India with rich literary heritage."}},{"state_id": 2,"state_name": "Arunachal Pradesh","type": "State","neighbors": ["Assam", "Nagaland", "China", "Myanmar", "Bhutan"],"info": {"1": "Called 'Land of Rising Sun' as sunrise happens first here in India. Home to over 26 major tribes and 100 sub-tribes. Has more than 500 species of orchids.","2": "Losar (Tibetan New Year), Mopin, Solung, Dree, Si-Donyi, and Reh festivals are celebrated. Each tribe has unique festivals celebrating harvest, nature, and ancestors.","3": "Famous for Thangka paintings, wood carving, bamboo and cane craft, carpet weaving, and traditional masks. Monpa tribe creates beautiful Buddhist art and scroll paintings.","4": "Folk dances include Bardo Chham (masked dance), Aji Lamu, Pasi Kongki, Ponung, and Popir dance. Most dances are performed during festivals and rituals.","5": "Cuisine includes Thukpa, Momos, Apong (rice beer), Pika Pila, bamboo shoot dishes, Lukter, Ngatok, and various meat preparations. Food is simple and organic.","6": "Traditional attire includes colorful woven jackets, skirts with intricate designs. Sherdukpen women wear Chupa. Men wear tunics and wraparound garments called Tongpen.","7": "Famous for Tawang Monastery (largest in India), pristine natural beauty, biodiversity, tribal culture, Buddhist heritage, adventure tourism, and strategic border location.","8": "No single dominant language - major languages include Nyishi, Adi, Galo, Apatani, and English. Hindi serves as lingua franca. Each tribe has distinct language."}}]}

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
with open('states_data.json', 'w', encoding='utf-8') as f:
    json.dump(transformed_data, f, indent=2, ensure_ascii=False)

print(f"✅ Generated states_data.json with {len(transformed_data)} states/UTs")
print(f"States included: {', '.join([v['name'] for v in transformed_data.values()])}")
