AI Chatbot with NLP (Task 3)

This project is a terminal-based chatbot built using Python and spaCy NLP.
It can handle general conversations such as greetings, asking the date & time, location-based queries, and more.

Setup Instructions
1. Clone or Download the Project

If you got the Python file directly, skip this step.

2. Install Python Dependencies

Make sure you have Python 3.7+ installed.
Open PowerShell / Terminal and run:

pip install spacy colorama

3. Download spaCy English Model

The chatbot requires the English language model (en_core_web_sm):

python -m spacy download en_core_web_sm

4. Run the Chatbot

Navigate to the folder where your chatbot file is saved (e.g., chatbot_task3_realworld.py) and run:

python chatbot_task3_realworld.py

How to Use

Start the chatbot in terminal.

Type your messages (e.g., "hello", "what is the time", "where is Chennai").

Type exit to quit.

Example Conversation
🤖 AI Chatbot with Real-World Knowledge (spaCy NLP)
Type 'exit' to end the chat.
You: hello
Chatbot: Hi there! Need any help?
You: what is the time
Chatbot: The current time is 15:42:10.
You: where is Chennai
Chatbot: Chennai is a wonderful place! I recommend checking it on Google Maps.
You: exit
Chatbot: Goodbye! Have a great day!
✅ Colorful interface (using colorama)
✅ Real-world knowledge (time, date, location)
✅ NLP powered by spaCy
