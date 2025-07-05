# #snake game
# print("Game rules:\nPress 'A','W' and 'D' for the the required direction change")
# sn=['-','-','-','-']
# print(sn)

# ch=input()
# if ch=='A':
#     sn=['-','-','-','-',' ']
#     print(sn)
# elif ch=='D':
#     sn=[' ','-','-','-','-']
#     print(sn)
# else:
#     for i in range(10):
#         sn.append('-')
#         sn.pop(0)
#     print(sn)


# import random

# # Constants
# GRID_SIZE = 10  # 10x10 grid
# DIRECTIONS = {'W': (-1, 0), 'S': (1, 0), 'A': (0, -1), 'D': (0, 1)}

# # Initialize Snake (starting at center)
# snake = [[5, 5]]  # List of [row, col] positions
# apple = [random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)]

# # Game Loop
# while True:
#     # Print Grid (Text-based)
#     for r in range(GRID_SIZE):
#         for c in range(GRID_SIZE):
#             if [r, c] == apple:
#                 print('A', end=' ')  # Apple
#             elif [r, c] in snake:
#                 print('O', end=' ')  # Snake Body
#             else:
#                 print('.', end=' ')  # Empty Space
#         print()
    
#     # Get User Input
#     move = input("Move (WASD): ").upper()
#     if move not in DIRECTIONS:
#         print("Invalid Move! Use W, A, S, D.")
#         continue

#     # Calculate New Head Position
#     row_change, col_change = DIRECTIONS[move]
#     new_head = [snake[0][0] + row_change, snake[0][1] + col_change]

#     # Check for Wall Collision
#     if new_head[0] < 0 or new_head[0] >= GRID_SIZE or new_head[1] < 0 or new_head[1] >= GRID_SIZE:
#         print("Game Over! You hit the wall.")
#         break

#     # Move Snake: Insert New Head, Remove Tail (if no apple eaten)
#     snake.insert(0, new_head)  # Add new head at the front
#     if new_head == apple:
#         apple = [random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)]  # New apple
#     else:
#         snake.pop()  # Remove tail (keeps size constant unless eating)

#     print("\n" + "-" * 20)  # Divider for each frame



# import random
# import threading
# import time
# import sys

# # Constants
# GRID_SIZE = 10  # 10x10 grid
# DIRECTIONS = {'W': (-1, 0), 'S': (1, 0), 'A': (0, -1), 'D': (0, 1)}
# current_direction = 'D'  # Initial direction: Right

# # Initialize Snake
# snake = [[5, 5]]  # List of [row, col] positions
# apple = [random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)]

# # Function to Print the Grid
# def print_grid():
#     for r in range(GRID_SIZE):
#         for c in range(GRID_SIZE):
#             if [r, c] == apple:
#                 print('A', end=' ')  # Apple
#             elif [r, c] in snake:
#                 print('O', end=' ')  # Snake Body
#             else:
#                 print('.', end=' ')  # Empty Space
#         print()
#     print("-" * 20)

# # Function to Take Input Without Blocking
# def get_input():
#     global current_direction
#     while True:
#         key = input().upper()
#         if key in DIRECTIONS:
#             # Prevent reversing into itself
#             if (key == 'W' and current_direction != 'S') or \
#                (key == 'S' and current_direction != 'W') or \
#                (key == 'A' and current_direction != 'D') or \
#                (key == 'D' and current_direction != 'A'):
#                 current_direction = key

# # Start Input Thread (Non-blocking)
# input_thread = threading.Thread(target=get_input, daemon=True)
# input_thread.start()

# # Game Loop
# while True:
#     time.sleep(0.3)  # Move every 0.3 seconds

#     # Compute New Head Position
#     row_change, col_change = DIRECTIONS[current_direction]
#     new_head = [snake[0][0] + row_change, snake[0][1] + col_change]

#     # Check for Wall Collision
#     if new_head[0] < 0 or new_head[0] >= GRID_SIZE or new_head[1] < 0 or new_head[1] >= GRID_SIZE:
#         print("Game Over! You hit the wall.")
#         sys.exit()

#     # Check for Self-Collision
#     if new_head in snake:
#         print("Game Over! You hit yourself.")
#         sys.exit()

#     # Move Snake: Insert New Head, Remove Tail (if no apple eaten)
#     snake.insert(0, new_head)  # Add new head at the front
#     if new_head == apple:
#         apple = [random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)]  # New apple
#     else:
#         snake.pop()  # Remove tail (keeps size constant unless eating)

#     # Print the new state
#     print_grid()


