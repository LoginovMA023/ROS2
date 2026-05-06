#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        # Публикатор для чётных чисел
        self.publisher_ = self.create_publisher(Int32, 'even_numbers', 10)
        # Публикатор для переполнения
        self.overflow_publisher_ = self.create_publisher(Int32, 'overflow', 10)
        self.counter = 0
        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('Узел even_pub запущен!')

    def timer_callback(self):
        msg = Int32()
        msg.data = self.counter
        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {self.counter}')
        
        self.counter += 2
        
        # Если достигли 100 или больше
        if self.counter >= 100:
            overflow_msg = Int32()
            overflow_msg.data = self.counter
            self.overflow_publisher_.publish(overflow_msg)
            self.get_logger().warn(f'!!! ПЕРЕПОЛНЕНИЕ !!! Отправлено значение: {self.counter}')
            self.counter = 0

def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
