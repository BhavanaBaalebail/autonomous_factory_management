from agents.base_robot import BaseRobot
class RobotPackaging(BaseRobot):

    def finish_processing(self, part):

        print(f"{self.name}: Packaging complete for part {part}")
        print(f"🏭 Factory: Part {part} finished and ready for shipment")