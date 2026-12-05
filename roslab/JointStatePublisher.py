#publish four joint angles to the topic /joint_states\

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState ## used msg type from https://github.com/ros2/common_interfaces , in it the sensor_msg 

class JointStatePublisher(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')
        self.jointnames = ['joint1', 'joint2', 'joint3', 'joint4']
        self.jointangles = [0.0, 0.0, 0.0, 0.0]
        self.publisher_ = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        msg = JointState()
        msg.name = self.jointnames
        msg.position = self.jointangles
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.position)
        

def main(args=None):
    rclpy.init(args=None)
    joint_state_publisher = JointStatePublisher()
    rclpy.spin(joint_state_publisher)
    joint_state_publisher.destroy_node()
    rclpy.shutdown()    

if __name__ == '__main__':
    main()  

