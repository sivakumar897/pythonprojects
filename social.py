class SocialNetwork:
    def __init__(self):
        self.graph = {}

    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()

    def add_friendship(self, user1, user2):
        self.add_user(user1)
        self.add_user(user2)

        self.graph[user1].add(user2)
        self.graph[user2].add(user1)

    def remove_friendship(self, user1, user2):
        if user1 in self.graph and user2 in self.graph:
            self.graph[user1].discard(user2)
            self.graph[user2].discard(user1)

    def get_friends(self, user):
        return list(self.graph.get(user, []))
    


def mutual_friends(self, user1, user2):
    if user1 in self.graph and user2 in self.graph:
        return list(self.graph[user1] & self.graph[user2])
    return []
def suggest_friends(self, user):
    if user not in self.graph:
        return []

    suggestions = set()

    for friend in self.graph[user]:
        suggestions |= self.graph[friend]

    suggestions -= self.graph[user]
    suggestions.discard(user)

    return list(suggestions)


if __name__ == "__main__":
    sn = SocialNetwork()

    sn.add_friendship("Siva", "Ravi")
    sn.add_friendship("Siva", "Arun")
    sn.add_friendship("Ravi", "Kumar")
    sn.add_friendship("Arun", "Kumar")

    print("Siva's friends:", sn.get_friends("Siva"))
    print("Mutual friends (Ravi & Arun):", sn.mutual_friends("Ravi", "Arun"))
    print("Friend suggestions for Siva:", sn.suggest_friends("Siva"))