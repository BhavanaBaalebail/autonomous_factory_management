from agents.base_robot import BaseRobot
class RobotInspection(BaseRobot):

    def finish_processing(self, part):

        print(f"{self.name}: Inspection passed for part {part}")

        self.bus.publish("PART_READY", {"part": part, "next": "Packaging"})