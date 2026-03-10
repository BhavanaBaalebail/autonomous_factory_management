from agents.base_robot import BaseRobot


class RobotCNC(BaseRobot):

    def finish_processing(self, part):

        print(f"{self.name}: Finished CNC cutting for part {part}")

        self.bus.publish("PART_READY", {"part": part, "next": "PickPlace"})