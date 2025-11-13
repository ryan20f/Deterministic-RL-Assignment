import random

states = [(0, 0), (1, 0), (2, 0),
          (0, 1), (1, 1), (2, 1),
          (0, 2), (1, 2), (2, 2),
          (0, 3), (1, 3), (2, 3)]

terminal_states = [(1, 1), (1, 2), (2, 1), (2, 3)]

rewards = {
    (0, 0): 0, (1, 0): 0, (2, 0): 0,
    (0, 1): 0, (1, 1): -10, (2, 1): -20,
    (0, 2): 0, (1, 2): 10, (2, 2): 0,
    (0, 3): 0, (1, 3): 0, (2, 3): 20
}

actions = ['U', 'D', 'L', 'R']

def apply(state, action):
    x, y = state
    if action == 'U' and y > 0: return (x, y-1)
    if action == 'D' and y < 3: return (x, y+1)
    if action == 'L' and x > 0: return (x-1, y)
    if action == 'R' and x < 2: return (x+1, y)
    return state  # stay if invalid

Max_Iterations = 20
gamma = 0.1

# Random policy
policy = {}
for s in states:
    if s in terminal_states: continue
    policy[s] = random.choice(actions)

# Iteration Loop
for k in range(Max_Iterations):
    for s in states: V = {s:0 for s in states}  # reset V each iteration
    for value_loop in range(Max_Iterations):
        change = False
        for s in states:
            if s in terminal_states: continue
            s1 = apply(s, policy[s])
            v = V[s]
            V[s] = max(V[s], rewards[s1] + gamma * V[s1])
            if v != V[s]: change = True
        if not change:
            break

    # Improve policy:
    change = False
    for s in states:
        if s in terminal_states: continue
        best_v, best_a = float('-inf'), None
        for a in actions:
            s1 = apply(s, a)
            v = rewards[s1] + gamma * V[s1]
            if v > best_v: best_v = v; best_a = a
        if best_a != policy[s]:
            policy[s] = best_a
            change = True
    if not change:
        print(f"Converged after {k+1} iterations.")
        break


print(V)
print(policy)
        
