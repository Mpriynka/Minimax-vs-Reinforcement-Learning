import pygame
import numpy as np
from collections import deque
from model import Linear_QNet, QTrainer  # Assuming you have a Q-learning model and trainer implemented
from checkers_env import CheckersEnv  # Assuming you have implemented CheckersEnv class
from helper import plot  # Assuming you have a plot function for visualization

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW

# Initialize Pygame
pygame.init()

# Create the environment
env = CheckersEnv()

# Define Q-learning parameters and model
q_net = Linear_QNet(64, 64, ROW * COL)
trainer = QTrainer(q_net)
MAX_MEMORY = 100_000
BATCH_SIZE = 1000
REPLAY_START_SIZE = 1_000
GAMMA = 0.9
EPSILON = 0.9

# Main training loop
episodes = 1000  # Number of episodes to train
for episode in range(episodes):
    state = env.reset()
    episode_reward = 0
    step = 0
    done = False

    while not done:
        step += 1

        # Choose action based on epsilon-greedy policy
        if np.random.random() > EPSILON:
            action = np.random.choice(env.get_possible_actions())
        else:
            action = np.argmax(q_net.predict(state))

        # Perform action and get next state, reward, done status
        next_state, reward, done = env.step(action)

        # Store transition in replay memory
        trainer.remember(state, action, reward, next_state, done)

        # Update Q-network every batch size steps
        if step > REPLAY_START_SIZE and len(trainer.memory) > BATCH_SIZE:
            trainer.train_step(BATCH_SIZE, GAMMA)

        # Update current state
        state = next_state
        episode_reward += reward

    # Print episode information
    print(f"Episode: {episode + 1}, Reward: {episode_reward}")

# Plotting rewards over episodes
plot()

# Close Pygame
pygame.quit()
