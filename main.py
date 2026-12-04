import random

# Define the number and type of card
Number = ['ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'jack', 'queen', 'king']
Type = ['black', 'red', 'black', 'red']

# Make every card only appear once
deck = []
for n in Number:
    for t in Type:
        deck.append(f'{t} {n}')

random.shuffle(deck)

# Deal 7 cards
my_hand = []
for i in range(7):
    my_hand.append(deck.pop(0))

# Deal bot 7 cards - hidden
bot_hand = []
for i in range(7):
    bot_hand.append(deck.pop(0))

start = []
for i in range(1):
    start.append(deck.pop(0))

currentcard = start[0]
print(f"The starting card is: {currentcard}")

# MAIN LOOP - keeps going until someone has 0 cards
while len(my_hand) > 0 and len(bot_hand) > 0:

  # Player's turn
  print("\n--- YOUR TURN ---")
  print(f"Current card is: {currentcard}")
  print("Your hand is:")
  for card in my_hand:
    print(card)

  current_type, current_number = currentcard.split()

  # Check if you can play anything
  can_play = False
  for card in my_hand:
    card_type, card_number = card.split()
    if card_type == current_type or card_number == current_number:
      can_play = True
      break

  if not can_play:
    print("You have no matching card, so you pick up a card")
    if deck:
      my_hand.append(deck.pop(0))
  else:
    while True:
      play = input("\nPlay a card in your hand: ").lower()

      if play not in my_hand:
        print("That's not in your hand, try again!")
      else:
        play_type, play_number = play.split()
        if play_type != current_type and play_number != current_number:
          print(f"Can't play that! It has to be {current_type} or {current_number}")
        else:
          print(f"You played {play}")
          my_hand.remove(play)
          currentcard = play
          break

  print(f"You have {len(my_hand)} cards left")

  if len(my_hand) == 0:
    break

  # Bot's turn
  print("\n--- BOT TURN ---")
  print(f"Current card is: {currentcard}")
  current_type, current_number = currentcard.split()

  bot_played = False
  for card in list(bot_hand):
    bot_type, bot_number = card.split()
    if bot_type == current_type or bot_number == current_number:
      print(f"Bot played {card}")
      bot_hand.remove(card)
      currentcard = card
      bot_played = True
      break

  if not bot_played:
    print("Bot has no matching card, so it picks up a card")
    if deck:
      bot_hand.append(deck.pop(0))

  print(f"Bot has {len(bot_hand)} cards left")

# Winner message
print("\n--- GAME OVER ---")
if len(my_hand) == 0:
  print("You win!")
else:
  print("Bot wins!")
