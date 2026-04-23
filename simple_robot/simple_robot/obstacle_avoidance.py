import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped  # ✅ Changement ici
from sensor_msgs.msg import LaserScan

class ObstacleAvoidance(Node):

    def __init__(self):
        super().__init__('obstacle_avoidance')

        # Publisher corrigé avec TwistStamped
        self.publisher_ = self.create_publisher(TwistStamped, '/cmd_vel', 10)

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        twist = TwistStamped()  # ✅ Changement ici
        
        # Header obligatoire en Jazzy
        twist.header.stamp = self.get_clock().now().to_msg()  # ✅ Ajout

        front = msg.ranges[len(msg.ranges)//2]

        if front < 0.5:
            twist.twist.linear.x = 0.0       # ✅ twist.twist
            twist.twist.angular.z = 0.5
        else:
            twist.twist.linear.x = 0.2       # ✅ twist.twist
            twist.twist.angular.z = 0.0

        self.publisher_.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
