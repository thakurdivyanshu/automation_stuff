class Card:
    def __init__(self,suit,value):
        self.suit=suit
        self.value=value
    def __repr__(self):
        return f"{self.value} of {self.suit}"
class Deck:
    c=52
    def __init__(self):
        self.cards=[Card(s,v) for s in ("Hearts", "Diamonds", "Clubs", "Spades") for v in ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")]
    def count(self):
        return self.c
    def __repr__(self):
        return f"Deck of {self.count} cards"
    def _deal(self,n):
        if c>0:
            c=max(0,c-n)
        else:
            return ValueError("All cards have been dealt")
    def shuffle():
        pass
    def deal_card():
        pass
    
    