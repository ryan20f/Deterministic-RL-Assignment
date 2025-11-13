states = [(0,0), (1,0), (2,0),
          (0,1), (1,1), (2,1),
          (0,2), (1,2), (2,2),
          (0,3), (1,3), (2,3)]

actions = ['U', 'D', 'L', 'R']

rewards = {
    (0,0):0, (1,0):0, (2,0):0,
    (0,1):0, (1,1):-10, (2,1):-20,
    (0,2):0, (1,2):10, (2,2):0,
    (0,3):0, (1,3):0, (2,3):20
}

terminal_states = [(1,1), (1,2), (2,1), (2,3)]

# Initialize Q-table
Q = {}
for s in states:
    Q[s] = [0]*len(actions)

Max_Iterations = 50
gamma = 0.1  # change as needed

# Transition function
def apply(s, a):
    x, y = s
    if a == 'U': y -= 1
    elif a == 'D': y += 1
    elif a == 'L': x -= 1
    elif a == 'R': x += 1
    next_state = (x, y)
    if next_state not in states:
        return s
    return next_state

for k in range(Max_Iterations):
    change = False
    for s in states:
        if s in terminal_states: 
            continue
        for i, a in enumerate(actions):
            s1 = apply(s, a)
            max_q = max(Q[s1])
            q = rewards[s1] + gamma * max_q
            if q != Q[s][i]:
                Q[s][i] = q
                change = True
    if not change:
        print(f"Converged after {k+1} iterations.")
        break
print(Q)
print("-------------------------------------")

# Generate Policy
policy = {}
for s in states:
    if s in terminal_states: 
        continue
    policy[s] = None

for s in states:
    if s in terminal_states: 
        continue
    best_q, best_action = float('-inf'), None
    for i, a in enumerate(actions):
        if Q[s][i] > best_q: 
            best_q = Q[s][i]
            best_action = a
    if best_action != policy[s]: 
        policy[s] = best_action
print(policy)
