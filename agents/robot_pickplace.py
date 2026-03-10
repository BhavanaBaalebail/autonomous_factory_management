from agents.base_robot import BaseRobot
class RobotPickPlace(BaseRobot):

    def finish_processing(self, part):

        print(f"{self.name}: Finished pick and place for part {part}")

        self.bus.publish("PART_READY", {"part": part, "next": "Furnace"})