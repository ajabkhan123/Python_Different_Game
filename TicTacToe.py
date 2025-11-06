class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_player = 'X'

    def print_board(self):
        for i in range(3):
            print('|'.join(self.board[i*3:(i+1)*3]))
            if i < 2:
                print('-----')

    def make_move(self, position):
        if self.board[position] == ' ':
            self.board[position] = self.current_player
            if self.check_winner():
                print(f'Player {self.current_player} wins!')
                return True
            self.current_player = 'O' if self.current_player == 'X' else 'X'
        else:
            print('Invalid move. Try again.')
        return False

    def check_winner(self):
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # horizontal
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # vertical
            (0, 4, 8), (2, 4, 6)               # diagonal
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                return True
        return False

    def play(self):
        while ' ' in self.board:
            self.print_board()
            position = int(input(f'Player {self.current_player}, enter your move (0-8): '))
            if self.make_move(position):
                self.print_board()
                break
        else:
            print('It\'s a tie!')

if __name__ == "__main__":
    game = TicTacToe()
    game.play()