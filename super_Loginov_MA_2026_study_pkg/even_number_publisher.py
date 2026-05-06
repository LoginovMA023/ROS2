#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        
        # 1. Объявляем параметры со значениями по умолчанию
        self.declare_parameter('publish_frequency', 10.0)   # Гц
        self.declare_parameter('overflow_threshold', 100)
        self.declare_parameter('topic_name', 'even_numbers')
        
        # 2. Читаем значения параметров
        self.freq = self.get_parameter('publish_frequency').value
        self.threshold = self.get_parameter('overflow_threshold').value
        self.topic_base = self.get_parameter('topic_name').value
        
        # 3. Создаём топики (относительные имена, без /)
        self.publisher_ = self.create_publisher(Int32, self.topic_base, 10)
        self.overflow_publisher_ = self.create_publisher(Int32, 'overflow', 10)
        
        self.counter = 0
        
        # 4. Создаём таймер с параметризуемой частотой
        timer_period = 1.0 / self.freq
        self.timer = self.create_timer(timer_period, self.timer_callback)
        
        self.get_logger().info(f'Узел even_pub запущен! Частота: {self.freq} Гц, '
                               f'Порог: {self.threshold}, Топик: {self.topic_base}')

    def timer_callback(self):
        msg = Int32()
        msg.data = self.counter
        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {self.counter}')
        
        self.counter += 2
        
        # Используем параметризуемый порог переполнения
        if self.counter >= self.threshold:
            overflow_msg = Int32()
            # Публикуем значение, при котором произошло переполнение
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
