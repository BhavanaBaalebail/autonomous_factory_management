import time

from agents.robot_loader import RobotLoader
from agents.robot_cnc import RobotCNC
from agents.robot_pickplace import RobotPickPlace
from agents.robot_furnace import RobotFurnace
from agents.robot_inspection import RobotInspection
from agents.robot_packaging import RobotPackaging
from communication.message_bus import MessageBus


class ProductionLine:

    def __init__(self):

        self.bus = MessageBus()

        self.loader = RobotLoader("Robot1 Loader", "Loader", self.bus, 2)
        self.cnc = RobotCNC("Robot2 CNC", "CNC", self.bus, 6)
        self.pick = RobotPickPlace("Robot3 PickPlace", "PickPlace", self.bus, 4)
        self.furnace = RobotFurnace("Robot4 Furnace", "Furnace", self.bus, 8)
        self.inspect = RobotInspection("Robot5 Inspection", "Inspection", self.bus, 3)
        self.pack = RobotPackaging("Robot6 Packaging", "Packaging", self.bus, 2)

        self.robots = [
            self.loader,
            self.cnc,
            self.pick,
            self.furnace,
            self.inspect,
            self.pack
        ]

        self.part_id = 100
        self.last_part_time = 0

    def start_factory(self):

        simulation_time = 0
        max_time = 40

        while simulation_time < max_time:

            

            # load new part every 5 seconds
            if simulation_time - self.last_part_time >= 5:

                print(f"Factory Owner: releasing part {self.part_id}")

                self.loader.queue.append(self.part_id)

                self.part_id += 1
                self.last_part_time = simulation_time

            # every robot performs one step
            for robot in self.robots:
                robot.step()

            time.sleep(1)

            simulation_time += 1