import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Range
from std_msgs.msg import Float64


class ReactiveNavigator(Node):
	def __init__(self):
		super().__init__('reactive_navigator')
		self.create_subscription(Range, '/sonar_scan', self.sonar_callback, 10)
		self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)
		self.turret_pub = self.create_publisher(Float64, '/turret_angle', 10)
		self.create_timer(0.1, self.control_loop)

		self.front_dist = None
		self.step = 0

	def sonar_callback(self, msg: Range):
		self.front_dist = msg.range

	def control_loop(self):
		if self.front_dist is None:
			return

		cmd = Twist()
		turret = Float64()
		turret.data = 0.0

		if self.front_dist >= 0.2:
			cmd.linear.x += 0.25
		else:
			cmd.linear.x = 0.0

		self.cmd_vel_pub.publish(cmd)
		self.turret_pub.publish(turret)
		self.step += 1

def main(args=None):
	rclpy.init(args=args)
	node = ReactiveNavigator()
	try:
		rclpy.spin(node)
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		if rclpy.ok():
			rclpy.shutdown()


if __name__ == '__main__':
	main()
