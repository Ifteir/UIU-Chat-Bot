import difflib

def load_qa_pairs(filename="UIUDATA.txt"):
    qa_pairs = []
    try:
        with open(filename, "r", encoding='utf-8') as file:
            lines = file.read().split('\n')
        question = ""
        for line in lines:
            if line.startswith("Q:"):
                question = line[3:].strip()
            elif line.startswith("A:") and question:
                answer = line[3:].strip()
                qa_pairs.append((question, answer))
                question = ""
    except FileNotFoundError:
        pass
    return qa_pairs

qa_pairs = load_qa_pairs()

def get_bot_response(user_input):
    user_input_clean = user_input.strip().lower()

    if user_input_clean in ["hi", "hello", "hey"]:
        return "Hi there!"

    # Create a mapping of cleaned questions to original questions
    question_map = {}
    for q, a in qa_pairs:
        question_map[q.lower()] = (q, a)

    # Get closest match from lowercase questions
    match = difflib.get_close_matches(user_input_clean, list(question_map.keys()), n=1, cutoff=0.4)

    if match:
        original_q, answer = question_map[match[0]]
        return answer

    return "I'm sorry, I couldn't understand your question. Could you rephrase it?"


def add_question_answer(question, answer, filename="UIUDATA.txt"):
    if question and answer:
        with open(filename, "a", encoding='utf-8') as file:
            file.write(f"\nQ: {question.strip()}\nA: {answer.strip()}")
        global qa_pairs
        qa_pairs = load_qa_pairs()
        return True
    return False
