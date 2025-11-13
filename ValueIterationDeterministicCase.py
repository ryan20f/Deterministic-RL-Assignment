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

V = {}
for s in states:
    V[s] = 0

Max_Iterations = 20
gamma = 0.9

def apply(s, a):
    x, y = s
    if a == 'U' and y > 0: return (x, y-1)
    if a == 'D' and y < 3: return (x, y+1)
    if a == 'L' and x > 0: return (x-1, y)
    if a == 'R' and x < 2: return (x+1, y)
    return s

# Value iteration
for k in range(Max_Iterations):
    change = False
    for s in states:
        if s in terminal_states:
            continue
        for a in actions:
            s1 = apply(s, a)
            v = V[s]
            V[s] = max(V[s], rewards[s1] + gamma * V[s1])
            if v != V[s]:
                change = True
    if not change:
        print(f"Converged after {k+1} iterations.")
        break

print(V)

# Generate policy:
policy = {}
for s in states:
    policy[s] = None

for s in states:
    if s in terminal_states:
        continue
    best_v, best_action = float('-inf'), None
    for a in actions:
        s1 = apply(s, a)
        if s1 in terminal_states:
            v = rewards[s1]
        else:
            v = V[s1]
        if v > best_v:
            best_v = v
            best_action = a
    policy[s] = best_action  # <-- same as your original logic!

print(policy)

