#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from my_interfaces.msg import RobotStatus

class MonitorNode(Node):
    def __init__(self):
        super().__init__('monitor')

        self.declare_parameter("low_battery_threshold", 20.0)
        self.low_battery_threshold = self.get_parameter("low_battery_threshold").value

        self.add_on_set_parameters_callback(self.parameter_callback)
        
        self.subscription = self.create_subscription(
            RobotStatus,
            'robot_status', 
            self.listener_callback,
            10
        )

        self.get_logger().info('Monitor node has been started. Tracking battery level...')

    def parameter_callback(self, params):
        for param in params:
            if param.name == "low_battery_threshold":
                if not (0.0 <= param.value <= 100.0):
                    self.get_logger().warn(f"{param.name} = {param.value} must be between 0 and 100")
                    return SetParametersResult(
                        successful = False,
                        reason = f"{param.name} must be between 0 and 100"
                    )
                
                self.low_battery_threshold = param.value
                self.get_logger().info(f"low battery thresold updated to {self.low_battery_threshold}%")

        return SetParametersResult(successful=True)

    def listener_callback(self, msg):
        self.get_logger().info(f"Listening -> [{msg.name}] Battery: {msg.battery:.1f}% | Speed: {msg.speed} m/s")
        
        if msg.battery < self.low_battery_threshold:
            self.get_logger().warn(f"WARNING! Battery is at a critical level: {msg.battery:.1f}%!")

def main(args=None):
    rclpy.init(args=args)
    node = MonitorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()