"""A simple message bus for agents to communicate with each other.
subscribe → listen for messages
publish → send messages
"""
class MessageBus:

    def __init__(self):
        self.subscribers = {}

    def subscribe(self, topic, agent):

        if topic not in self.subscribers:
            self.subscribers[topic] = []

        self.subscribers[topic].append(agent)

    def publish(self, topic, message):

        print(f"\n MESSAGE BUS → {topic} : {message}")

        if topic in self.subscribers:
            for agent in self.subscribers[topic]:
                agent.receive(topic, message)