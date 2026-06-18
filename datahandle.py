import json
import random as r
def read_data()->dict:
    with open('data1.json','r')as f:
        data = json.load(f)
    return data

# Just to get the path to settings File
from pathlib import Path

SETTINGS_FILE = Path("settings.json")
# Default Settings
DEFAULT_SETTINGS = {
    "Music": 1,
    "Sound": 1,
    "Best Score": 0
}

def get_gameState():
    if not SETTINGS_FILE.exists():
        with open(SETTINGS_FILE, "w") as f:
            json.dump(DEFAULT_SETTINGS, f, indent=4)

        return DEFAULT_SETTINGS.copy()
    with open("settings.json", "r") as f:
        return json.load(f)

def save_gameState(data:dict):
    with open('settings.json','w') as f:
        json.dump(data, f, indent= 4)


class Question:
    data = read_data()
    INDEX_LIST = [i for i in range(0,len(data))]
    def __init__(self):
        ques = self.__class__.read_question()
        self.question = ques['question'] # returns a string like "What is 2 + 3 ?"
        self.option = ques['options'] # returns a list of strings like ["4","5","6","7"]
        self.correct = ques['correct_answer']# returns currect string from option like "5"
    
    @classmethod
    def read_question(cls):
        r.shuffle(cls.INDEX_LIST)
        ques = cls.data[cls.INDEX_LIST[0]]
        cls.INDEX_LIST.pop(0)
        return ques
    
    def algebric_question(self):
        op = r.randint(0, 2)

        if op == 2:
            # multiplication mode
            b = r.randint(2, 31)
            a = r.randint(2, min(99 // b, 31))

            answer = a * b
            ques = f"What is {a} / ?? = 1/{b}"

        else:
            b = r.randint(21, 50)
            a = r.randint(b+1, max( b+2, 99-b))

            if op == 0:
                answer = a - b
                ques = f"What is {a} - ?? = {b}"

            else:
                answer = b - a
                ques = f"What is {a} + ?? = {b}"

        options = {answer}

        while len(options) < 4:
            if op == 2:
                fake = r.randint(1, 105)
            else:
                fake = answer + r.randint(-50, 50)

            options.add(fake)

        options = list(options)
        r.shuffle(options)
    
        return {
            "question": ques,
            "options": [str(x) for x in options],
            "correct_answer": str(answer)
        }
             
        
    def next_question(self):
        if not len(self.__class__.INDEX_LIST):
            ques = self.algebric_question()
            self.question = ques['question']
            self.option = ques['options']
            self.correct = ques['correct_answer']
            return
            # raise IndexError("No More Question Left")
        ques = self.__class__.data[self.__class__.INDEX_LIST[0]]
        self.question = ques['question'] # returns a string like "What is 2 + 3 ?"
        self.option = ques['options'] # returns a list of strings like ["4","5","6","7"]
        self.correct = ques['correct_answer']# returns currect string from option like "5"
        self.__class__.INDEX_LIST.pop(0)
    
    @classmethod
    def reload_data(cls):
        cls.data = read_data()
        cls.INDEX_LIST = [i for i in range(0,len(cls.data))]
        cls.read_question()
