import random
def rock_paper_scissors():
    options = ['Rock', 'Paper', 'Scissors']
    print('Let\'s play Rock, Paper, Scissors!')
    player_turn = input('>')
    turn = random.randint(0,2)
    computer_turn = options[turn]
    if computer_turn == player_turn.title():
        print(f'I picked {computer_turn} too, it\'s a draw!')
    elif player_turn.title() == 'Rock' and computer_turn == 'Scissors' or player_turn.title() == 'Paper' and computer_turn == 'Rock' or player_turn.title() == 'Scissors' and computer_turn == 'Paper':
        print(f'I picked {computer_turn}, so you won!')
    elif player_turn.title() == 'Scissors' and computer_turn == 'Rock' or player_turn.title() == 'Rock' and computer_turn == 'Paper' or player_turn.title() == 'Paper' and computer_turn == 'Scissors':
        print(f'I picked {computer_turn}, so you lost! Better luck next time!')
    else:
        print('That\'s not a valid answer.')


print('Do you want to play?')
question = input('>')
while question.lower() == 'yes':
    rock_paper_scissors()
    print('Keep playing?')
    question = input('>')
print('Thanks for playing!')