import random
def create_deck():
  suits = ["♥", "♦", "♣", "♠"]
  ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
  deck = []

  for suit in suits:
    for rank in ranks:
      deck.append((suit, rank))
  random.shuffle(deck)
  return deck

def draw_card(deck, num_cards):
  hand = []
  while num_cards > 0:
    if deck:
      hand.append(deck.pop())
      num_cards -= 1
    else:
      break
  return hand, deck

def show_card(card):
  space = " "
   if len(card[1]) == 2:
     space = ""
   print (f"""
   +-------+
   |{card[1]}     {space}|
   |       |
   |   {card[0]}   |
   |       |
   |{space}     {card[1]}|
   +-------+
   """)
  

deck = create_deck()
 
while len(deck) > 0:
  user_input = input("How many cards do you want to draw? ")
  num_cards = int(user_input)
  hand, deck = draw_card(deck, num_cards)
  for card in hand:
    show_card(hand)
else:
  print("We ran out of cards")
