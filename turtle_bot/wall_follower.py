#!/usr/bin/env python3
import rclpy
import math
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
 
 
class wallfollowerNode(Node): 
    def __init__(self):
        super().__init__("wall_follower")
        self.wall_lost = bool()
        self.future_wall = float()
        self.wall_ = float()
        self.declare_parameter("wall_distance",0.65)
        self.declare_parameter("forward_speed",0.6)
        self.wall_distance = self.get_parameter("wall_distance").value  # meters
        self.forward_speed = self.get_parameter("forward_speed").value  # meters/second

        self.subscriber_ = self.create_subscription(LaserScan,"/scan",self.laser_callback,10,)
        self.publisher_  = self.create_publisher(Twist,"/cmd_vel",10)
 


    def laser_callback(self,msg= LaserScan):
        # --- Raw fields ---
        angle_min = msg.angle_min        # rad
        angle_max = msg.angle_max        # rad
        angle_inc = msg.angle_increment  # rad
        ranges = msg.ranges              # list[float]
        intensities = msg.intensities    # list[float] (may be empty)
        theta_60 = 1.0472      # 60 deg
        theta_90 = 1.5708     # 90 deg
        theta = math.radians(30)  # 30 degrees in radians

        front_range = []
        angle = angle_min
        for i, r in enumerate(ranges):
            if math.isfinite(r):  # ignore inf / nan
                if(angle >= -0.523598776 and angle <= 0.523598776 ):
                    front_range.append(r)
            angle += angle_inc
        front_min = self.safe_check(front_range)

        i_60 = int((theta_60 - msg.angle_min) / msg.angle_increment)
        i_90 = int((theta_90 - msg.angle_min) / msg.angle_increment)

        i_60 = max(0, min(i_60, len(msg.ranges)-1))
        i_90 = max(0, min(i_90, len(msg.ranges)-1))

        d2 = msg.ranges[i_60] if math.isfinite(msg.ranges[i_60]) else float('inf')
        d1 = msg.ranges[i_90] if math.isfinite(msg.ranges[i_90]) else float('inf')
        self.future_wall = d2
        self.wall_ = d1

        self.wall_lost = False
        if self.wall_ >= 2.0 :
            self.wall_lost = True

        if front_min < 0.6:
            msg = Twist()
            msg.linear.x = 0.0
            msg.angular.z = -0.6  
            self.publisher_.publish(msg)
            return
        if self.wall_lost:
            msg = Twist()
            msg.linear.x = 0.03
            msg.angular.z = 0.8  
            self.publisher_.publish(msg)
            return
        else:
            alpha = math.atan2(self.future_wall*math.cos(theta) - self.wall_, self.future_wall*math.sin(theta))
            D_error = self.wall_ * math.cos(alpha) - self.wall_distance
            self.get_logger().info(str(D_error))
            msg = Twist()
            if D_error < -0.3:
                msg.angular.z = max(min(0.4 * D_error, 1.0), -1.0) - 0.3      # Limit angular velocity        
                msg.linear.x = self.forward_speed*0.8
            else:
                msg.angular.z = max(min(0.4 * D_error, 1.0), -1.0)       # Limit angular velocity        
                msg.linear.x = self.forward_speed
            
            self.publisher_.publish(msg)
                
    def safe_check(self, arr):
        return min(arr) if arr else float('inf')



     
def main(args=None):
    rclpy.init(args=args)
    node = wallfollowerNode() 
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
