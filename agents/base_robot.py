from collections import deque


class BaseRobot:

    def __init__(self, name, stage, bus, process_time):

        self.name = name
        self.stage = stage
        self.bus = bus
        self.process_time = process_time

        self.queue = deque()

        self.current_part = None
        self.time_remaining = 0

        bus.subscribe("PART_READY", self)
        self.paused = False
        bus.subscribe("ERROR", self)
        bus.subscribe("RESUME", self)

    def receive(self, topic, message):

        if topic == "PART_READY" and message["next"] == self.stage:
            part = message["part"]
            print(f"{self.name}: Received part {part}")
            self.queue.append(part)
        
        if topic == "ERROR":
            self.paused = True
            print(f"{self.name}: Pausing due to factory error")

        if topic == "RESUME":
            self.paused = False
            print(f"{self.name}: Resuming operations")

    def step(self):
        if self.paused:
            return

        # if robot is processing
        if self.current_part is not None:

            self.time_remaining -= 1

            if self.time_remaining <= 0:
                finished_part = self.current_part
                self.current_part = None
                self.finish_processing(finished_part)

        # if idle start next job
        if self.current_part is None and self.queue:
            part = self.queue.popleft()
            self.current_part = part
            self.time_remaining = self.process_time
            print(f"{self.name}: Started processing part {part}")

    def finish_processing(self, part):
        raise NotImplementedError