#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from turtlesim.msg import Pose
from tf2_ros import TransformBroadcaster
import math
from tf_transformations import quaternion_from_euler

class TurtleTFBroadcaster(Node):
    def __init__(self):
        super().__init__('turtle_tf_broadcaster')
        
        # Подписываемся на положение черепашки
        self.subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )
        
        # Создаём вещатель TF
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # Параметры движения морковки
        self.radius = 2.0          # Радиус вращения вокруг черепашки
        self.angular_speed = 0.8   # Скорость вращения (радиан в секунду)
        self.angle = 0.0           # Текущий угол
        
        self.get_logger().info('TF Broadcaster запущен!')
    
    def pose_callback(self, msg):
        # 1. Публикуем трансформацию от world к turtle1 (статическая)
        t_world_turtle = TransformStamped()
        t_world_turtle.header.stamp = self.get_clock().now().to_msg()
        t_world_turtle.header.frame_id = 'world'
        t_world_turtle.child_frame_id = 'turtle1'
        t_world_turtle.transform.translation.x = msg.x
        t_world_turtle.transform.translation.y = msg.y
        t_world_turtle.transform.translation.z = 0.0
        
        # Поворот черепашки (из её угла в кватернион)
        q = quaternion_from_euler(0, 0, msg.theta)
        t_world_turtle.transform.rotation.x = q[0]
        t_world_turtle.transform.rotation.y = q[1]
        t_world_turtle.transform.rotation.z = q[2]
        t_world_turtle.transform.rotation.w = q[3]
        
        self.tf_broadcaster.sendTransform(t_world_turtle)
        
        # 2. Публикуем трансформацию от turtle1 к carrot1 (динамическая)
        # Обновляем угол морковки (вращается вокруг черепашки)
        self.angle += self.angular_speed * 0.05  # ~0.05 секунды между вызовами
        if self.angle > 2 * math.pi:
            self.angle -= 2 * math.pi
        
        # Вычисляем положение морковки относительно черепашки
        carrot_x = self.radius * math.cos(self.angle)
        carrot_y = self.radius * math.sin(self.angle)
        
        t_turtle_carrot = TransformStamped()
        t_turtle_carrot.header.stamp = self.get_clock().now().to_msg()
        t_turtle_carrot.header.frame_id = 'turtle1'
        t_turtle_carrot.child_frame_id = 'carrot1'
        t_turtle_carrot.transform.translation.x = carrot_x
        t_turtle_carrot.transform.translation.y = carrot_y
        t_turtle_carrot.transform.translation.z = 0.0
        t_turtle_carrot.transform.rotation.x = 0.0
        t_turtle_carrot.transform.rotation.y = 0.0
        t_turtle_carrot.transform.rotation.z = 0.0
        t_turtle_carrot.transform.rotation.w = 1.0
        
        self.tf_broadcaster.sendTransform(t_turtle_carrot)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleTFBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
