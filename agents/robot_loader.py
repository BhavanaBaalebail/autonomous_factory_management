from agents.base_robot import BaseRobot


class RobotLoader(BaseRobot):

    def finish_processing(self, part):

        print(f"{self.name}: Finished loading raw material for part {part}")

        # send part to CNC stage
        self.bus.publish("PART_READY", {"part": part, "next": "CNC"})