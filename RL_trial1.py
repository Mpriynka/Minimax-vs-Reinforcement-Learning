import gymnasium as gym

env = gym.make("ALE/VideoCheckers-v5", render_mode="human")
env.reset()
env.metadata['render_fps'] = 10
done = False

while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    if terminated or truncated:
        observation, info = env.reset()
    env.render()

env.close()

########################## REFERENCES ###############################
'''

(gymnasium VideoCheckers documentation)
https://gymnasium.farama.org/environments/atari/video_checkers/

(Gymnasium documentation: installation purpose)
https://pypi.org/project/gymnasium/

install:
pip install gymnasium
pip install "gymnasium[atari]"


(Make your own custom environment)
https://gymnasium.farama.org/tutorials/gymnasium_basics/environment_creation/#sphx-glr-tutorials-gymnasium-basics-environment-creation-py


'''
