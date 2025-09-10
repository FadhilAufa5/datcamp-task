import numpy as np
import gymnasium as gym

# Buat environment FrozenLake (4x4)
env = gym.make("FrozenLake-v1", is_slippery=False, render_mode="ansi")

# Inisialisasi Q-table
Q = np.zeros((env.observation_space.n, env.action_space.n))

# Parameter Q-Learning
alpha = 0.1
gamma = 0.9
epsilon = 0.8
episodes = 1000

# Training
for episode in range(episodes):
    state = env.reset()[0]
    done = False

    while not done:
        if np.random.uniform(0, 1) < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(Q[state])

        next_state, reward, done, truncated, info = env.step(action)
        old_value = Q[state, action]
        next_max = np.max(Q[next_state])

        Q[state, action] = old_value + alpha * (reward + gamma * next_max - old_value)
        state = next_state

# Uji hasil
state = env.reset()[0]
print(env.render())  # render pertama
done = False
print("Langkah agen:")

while not done:
    action = np.argmax(Q[state])
    state, reward, done, truncated, info = env.step(action)
    print(env.render())  # render setiap langkah
