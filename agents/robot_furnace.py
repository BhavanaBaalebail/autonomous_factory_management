from agents.base_robot import BaseRobot
import random

class RobotFurnace(BaseRobot):

    def finish_processing(self, part):

        # simulate furnace failure
        if random.random() < 0.4:  # 40% chance of failure

            print(f"{self.name}: ⚠ Furnace overheating detected!")

            self.bus.publish("ERROR", {"stage": "Furnace"})

            print("Maintenance fixing furnace...")

            import time
            time.sleep(4)

            print("Furnace repaired")

            self.bus.publish("RESUME", {})

        print(f"{self.name}: Heat treatment complete for part {part}")

        self.bus.publish("PART_READY", {"part": part, "next": "Inspection"})