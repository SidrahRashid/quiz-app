import random

questions = [
    {"question": "What is the capital of France?", "options": ["Berlin", "Madrid", "Paris"], "answer": "Paris"},
    {"question": "Which planet is known as the Red Planet?", "options": ["Mars", "Jupiter", "Saturn"], "answer": "Mars"},
    {"question": "Who wrote 'Romeo and Juliet'?", "options": ["Shakespeare", "Hemingway", "Dickens"], "answer": "Shakespeare"},
    {"question": "What is the square root of 64?", "options": ["6", "8", "10"], "answer": "8"},
    {"question": "What is the chemical symbol for water?", "options": ["O2", "H2O", "CO2"], "answer": "H2O"},
    {"question": "Who painted the Mona Lisa?", "options": ["Van Gogh", "Picasso", "Da Vinci"], "answer": "Da Vinci"},
    {"question": "Which is the largest mammal?", "options": ["Elephant", "Blue Whale", "Giraffe"], "answer": "Blue Whale"},
    {"question": "What language is spoken in Brazil?", "options": ["Spanish", "Portuguese", "French"], "answer": "Portuguese"},
    {"question": "What gas do plants absorb?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide"], "answer": "Carbon Dioxide"},
    {"question": "What is 9 x 7?", "options": ["63", "72", "56"], "answer": "63"},
    {"question": "Which ocean is the largest?", "options": ["Atlantic", "Pacific", "Indian"], "answer": "Pacific"},
    {"question": "Which country hosted the 2016 Olympics?", "options": ["China", "Brazil", "USA"], "answer": "Brazil"},
    {"question": "Which instrument has keys, pedals, and strings?", "options": ["Guitar", "Piano", "Flute"], "answer": "Piano"},
    {"question": "What is the main ingredient in guacamole?", "options": ["Avocado", "Tomato", "Onion"], "answer": "Avocado"},
    {"question": "What is the hardest natural substance?", "options": ["Gold", "Iron", "Diamond"], "answer": "Diamond"},
]

random.shuffle(questions)
