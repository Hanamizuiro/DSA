from queue import Queue


def matchmake(queue: Queue, user: tuple[str, str]) -> str:
    name, action = user
    if action == "join":
        queue.push(name)
    elif action == "leave":
        temp_list = []
        while queue.size() > 0:
            temp_list.append(queue.pop())
        for existing_user in reversed(temp_list):
            if existing_user != name:
                queue.push(existing_user)
    if queue.size() >= 4:
        user1 = queue.pop()
        user2 = queue.pop()
        return f"{user1} matched {user2}!"

    return "No match found"
    
