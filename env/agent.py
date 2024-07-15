import pygame
import numpy as np
from collections import deque
from model import Linear_QNet, QTrainer  
from checkers_env import CheckersEnv 
from helper import plot  

SIZE = 800
ROW, COL = 8, 8
SQUARE_SIZE = SIZE // ROW


pygame.init()
env = CheckersEnv()

q_net = Linear_QNet(64, 64, ROW * COL)
trainer = QTrainer(q_net)
MAX_MEMORY = 100_000
BATCH_SIZE = 1000
REPLAY_START_SIZE = 1_000
GAMMA = 0.9
EPSILON = 0.9

episodes = 1000 
for episode in range(episodes):
    state = env.reset()
    episode_reward = 0
    step = 0
    done = False

    while not done:
        step += 1

        if np.random.random() > EPSILON:
            action = np.random.choice(env.get_possible_actions())
        else:
            action = np.argmax(q_net.predict(state))
        next_state, reward, done = env.step(action)

        trainer.remember(state, action, reward, next_state, done)

        if step > REPLAY_START_SIZE and len(trainer.memory) > BATCH_SIZE:
            trainer.train_step(BATCH_SIZE, GAMMA)

        state = next_state
        episode_reward += reward

    print(f"Episode: {episode + 1}, Reward: {episode_reward}")

plot()
pygame.quit()
