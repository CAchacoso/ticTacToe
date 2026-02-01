#Tic Tac Toe Game
class Board:
	def __init__(self):
		self.board = [' ' for _ in range(9)] # Create the Tic Tac Toe board

	def display_board(self):
		#Print the board
		print(f"{self.board[0]} | {self.board[1]} | {self.board[2]}")
		print(f"--+--+--")
		print(f"{self.board[3]} | {self.board[4]} | {self.board[5]}")
		print(f"--+--+--")
		print(f"{self.board[6]} | {self.board[7]} | {self.board[8]}")

	def is_winner(self, player):
		win_conditions = [
		[0,1,2], [3,4,5], [6,7,8],
		[0,3,6], [1,4,7], [2,5,8],
		[0,4,8], [2,4,6]
		]
		for condition in win_conditions:
			if all(self.board[i] == player for i in condition):
				return True
			return False

	def is_full(self):
		return ' ' not in self.board

class Player:
	def __init__(self, symbol):
		self.symbol = symbol

	def make_move(self, board, position):
		if board.board[position] == ' ':
			board.board[position] = self.symbol
			return True
		return False

def play_game():
	board = Board()
	player1 = Player('X')
	player2 = Player('O')
	current_player = player1
	game_over = False

	while not game_over:
		board.display_board()
		print(f"Player {current_player.symbol}, it's your turn!")

		#Player Move
		move = int(input("Enter position (0-8): "))

		#Validate Move
		if current_player.make_move(board, move):
			if board.is_winner(current_player.symbol):
				board.display_board()
				print(f"Player {current_player.symbol} is the winner!")
				game_over = True
			elif board.is_full():
				board.display_board()
				print("It's a tie!")
				game_over = True
			else:
				#Switch to the other player
				current_player = player1 if current_player == player2 else player2
		else:
			print("Invalid move, please try again!")