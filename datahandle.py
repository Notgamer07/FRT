import json
import random as r
def read_data()->dict:
    with open('data1.json','r')as f:
        data = json.load(f)
    return data

def get_gameState()->dict:
    with open('settings.json','r') as f:
        game_state = json.load(f)
    return game_state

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
        b = r.randint(21, 400)
        a = r.randint(b + 1, 402)
        op = r.randint(0, 2)
        if op == 0:
            # a - x = b  => x = a - b
            answer = a - b
            ques = f"What is {a} - ?? = {b}"
        elif op == 1:
            # a + x = b  => x = b - a
            answer = b - a
            ques = f"What is {a} + ?? = {b}"
        else:
            # a / x = 1/b => x = a * b
            answer = a * b
            ques = f"What is {a} / ?? = 1/{b}"
        
        options = [answer]
        
        while len(options) < 4:
            fake = answer + r.randint(-50, 50)
            if fake > 0:
                options.append(fake)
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
            print(self.correct)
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
