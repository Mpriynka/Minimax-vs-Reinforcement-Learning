# Development and Comparative Analysis of Minimax and Reinforcement Learning Algorithms for a Checkers Game



In this project, a series of intelligent agents have been developed based on different artificial intelligence techniques applied to game theory, such as Minimax or Reinforcement Learning. Their capabilities have been tested by playing games with each other and also against human players. Our goal is to compare and analyze the performance of these algorithms within the context of Checkers gameplay.

To achieve this, we have implemented two distinct algorithms: Minimax and Reinforcement Learning (RL)
1. The Minimax algorithm provides a traditional approach to decision-making in board games by exploring all possible moves and their outcomes recursively
2. On the other hand, RL employs a learning-based approach, continuously improving gameplay through interaction and feedback.


## Files:

ui_code.py              : pygame user interface with
                            1. Humam vs Human play
                            2. Human vs Minimax bot
                            3. Human vs RL bot
                            4. RL vs Minimax demonstration

rl_training__minimax.py : Training code for RL bot by playing against minimax bot

rl_training__rl.py      : Training code for RL bot by playing against another RL bot