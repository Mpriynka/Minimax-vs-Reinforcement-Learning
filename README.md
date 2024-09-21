# Developement, Comparision and Analysis of Minimax Algorithm and Reinforcement Learning through Implementation in Checkers game




## Table of contents
* [Introduction](#Introduction)
* [Installation](#Installation)
* [Start](#Start)
* [Minimax Bot](#Minimax Bot)
* [Reinforcement Learning Bot](#Reinforcement Learning Bot)
* [Comparision](#Comparision)
* [Analysis](#Analysis)




## Introduction
### Objective
Our work builds upon the foundational research of Santiago Videgain and Pablo Garcia Sanchez (2021) in their paper titled **’Performance Study of Minimax and Reinforcement Learning Agents Playing the Turn-based Game Iwoki’.**


**We have attempted to adapted the concepts and analysis methods from this paper and implement them for classic game of checkers.**


### Our Implementations:

1. A 2 player Checkers game
2. Minimax Bot
3. Reinforcement Learning Bot(Q Learning)
4. Minimax vs RL Game
5. Comparision and Analysis of these two bots against each other, Human player and Random agent





## Installation
Project is created with:
* Python 3.10

```
$ pip install numpy

```
```
$ pip install pygame

```

	
## Start
To run this project, run The ui_code file

```
$ python3 ui_code.py

```

To train the RL agent against Minimax Bot, run 

```
$ python3 rl_training__minimax.py
```

To train the RL agent against RL Bot, run 

```
$ python3 rl_training__rl.py
```


*Note: The required training json file needs to be created beforehand with empty dictionary*







## Minimax Bot

### Minimax Algorithm

The Minimax algorithm is a decision-making technique used in game theory. It helps players find the best possible move by creating a tree of all possible game states and assigning values to each outcome. The algorithm then works backward, selecting the move that leads to the highest value for the current player, assuming that both players are playing optimally.





### Recursion and Depth Limit

The Minimax algorithm can become computationally expensive as the search depth increases. The number of possible game states grows exponentially with depth, leading to longer computation times.

**We find depth 3 suitable to play against human. It provided good results without time lag.**





![image](.images/minimax_vs_random.png)

#### Observations

1. **Increased Depth, Increased Wins:** As the depth of the Minimax algorithm increases, the probability of the RL agent winning also tends to increase.

2. **Increased Depth, Slower Response:** As the depth increases, time required for the Minimax bot to compute its move also increases significantly. This is because the algorithm explores a larger number of possible game states as the depth grows.







## Reinforcement Learning Bot

### Q Learning

The Q-learning algorithm process is a Reinforcement learning algorithm where the agent learns by exploring the environment and updating the Q-table based on the rewards received.



### RL Bot Training by making it play against Minimax Bot

1. **Initial Training:** We began training the RL bot by having it compete against Minimax bot of varying depths, including depths 1, 2, and 3.

2. **Minimax State Caching:** To accelerate the Minimax evaluation process, we saved the Minimax state and its corresponding best action in a JSON file. This allowed us to reuse this information when necessary, avoiding redundant calculations.







![image](.images/training_against_minimax.png)



### Once RL bot wins a game against Minimax, it achieves perfect play against Minimax bot of that specific depth

This is because, for a specific board state, minimax algorithm follows a deterministic path based on its search depth. Consequently, the RL bot only requires sufficient exploration to identify weaknesses in Minimax’s decision-making process.

**While this training method allows the RL bot to excel against Minimax, it is not trained properly for playing against human opponents.**

Simply exploiting weaknesses in Minimax’s algorithm might not translate well to human-like strategies. 

Therefore, we also trained our RL agent against other RL agent to improve its generalizability and adaptability.






### RL Bot Training by making it play against RL Agent

1. In this training method, both agents learned concurrently, interacting and improving their strategies simultaneously.

2. The Q-table, which stores the board state and corrosponding Q values, was saved to a JSON file.

3. We  trained the agent on different combination of parameters and opponents(Minimax and RL).This involved training the model on approximately 700,000 episodes, distributed across different files.

4. We have gathered this statistical data by training our model against another RL agent for 100,000 episodes. During this training, we systematically varied the value of epsilon.






![image](.images/training_against_rl.png)



### Observations

1. **Consistent Performance:** The number of wins, losses, and draws remained relatively stable throughout the training process, indicating that both agents were learning at a similar pace. As the exploration rate decreased (epsilon decreased), more Q-values were updated, suggesting a shift towards exploitation.

 2. **State Exploration:** A significant number of new Q-values were added to the Q-table during training. This indicates that the model was encountering previously unseen game states, highlighting the vast complexity of the checkers game.

3. **Dump lag:** Loading and dumping of Qtable from JSON file takes time. This is due to increase in file size.

4. **Training Depth:** The agent was able to achieve 100% accuracy against a Minimax agent with a depth of 1 very early in training. However, it struggled to maintain this level of performance against a Minimax agent with a depth of 2, suggesting that lot more training is necessary for it to play effectively.



 
## Comparision

### Minimax Bot
#### Strengths
1. **No Training Required:** Minimax is a deterministic algorithm that doesn’t require any prior training or learning.

2. **Optimal Decision-Making:** Minimax assumes that both players always play their best moves, ensuring that it makes optimal decisions based on its search depth.


#### Weaknesses
1. **Depth Limitation:** The Bot becomes slow after increasing depth (more than 4).

2. **Static Strategy:** Always follow a same particular strategy based on its search depth, making it vulnerable to opponents who can adapt or exploit its weaknesses.



### RL Bot
#### Strengths
1. **Opponent Versatility:** RL bot can learn to play against various types of opponents.

2. **Faster Decisions:** An RL bot makes decisions faster than a minimax algorithm because they can retrieve actions from a Q-table instead of re-evaluating the entire game tree.


#### Weaknesses
1. **Training Time:** RL bots require significant training time to learn optimal policies.

2. **Initial Performance:** Before sufficient training, RL bot performs poorly and make suboptimal decisions.



## Analysis

#### With Human as opponent, Minimax bot plays better than RL bot.

#### In a Checkers game between Minimax bot and RL bots, The RL bot can exhibits perfect play when trained against Minimax bot of that specific depth.






