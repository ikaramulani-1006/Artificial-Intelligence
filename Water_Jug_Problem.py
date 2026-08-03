def water_jug_bfs():
    queue = [[(0, 0)]]
    visited = [(0, 0)]

    while len(queue) > 0:
        path = queue.pop(0)
        a, b = path[-1]
        if a == 2:
            return path

        state = (a, 3)  #3L
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

        state = (4, b)  # 4L
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

        state = (0, b)    # Empty 4L
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

        state = (a, 0)      # Empty 3L
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

        if a + b <= 3:          # Pour 4L Jug to 3L Jug
            state = (0, a + b)
        else:
            state = (a - (3 - b), 3)
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

        if a + b <= 4:           # Pour 3L Jug to 4L Jug
            state = (a + b, 0)
        else:
            state = (4, b - (4 - a))
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])

    return None


solution = water_jug_bfs()

print("Solution Path:")
for i in range(len(solution)):
    print("Step", i, ":", solution[i])