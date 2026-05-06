#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from tf2_ros import Buffer, TransformListener
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException
import math

class TurtleTFListener(Node):
    def __init__(self):
        super().__init__('turtle_tf_listener')
        
        # Буфер для хранения всех трансформаций
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        # Публикатор для управления черепашкой
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Таймер для периодического обновления позиции
        self.timer = self.create_timer(0.1, self.timer_callback)
        
        self.get_logger().info('TF Listener запущен!')
    
    def timer_callback(self):
        try:
            # Получаем трансформацию от world к carrot1
            transform = self.tf_buffer.lookup_transform(
                'world',           # Целевой фрейм (откуда смотрим)
                'carrot1',         # Исходный фрейм (что ищем)
                rclpy.time.Time()  # Последнюю доступную трансформацию
            )
            
            # Получаем координаты морковки в фрейме world
            carrot_x = transform.transform.translation.x
            carrot_y = transform.transform.translation.y
            
            # Отправляем команду черепашке двигаться к морковке
            cmd = Twist()
            
            # Расстояние до морковки
            distance = math.sqrt(carrot_x**2 + carrot_y**2)
            
            # Простой П-регулятор для движения к цели
            cmd.linear.x = min(2.0, distance)  # Скорость пропорциональна расстоянию, но не более 2
            
            # Угол к морковке
            angle_to_target = math.atan2(carrot_y, carrot_x)
            cmd.angular.z = angle_to_target * 1.5  # Поворачиваем к цели
            
            self.cmd_pub.publish(cmd)
            
            # Логируем расстояние до морковки
            if distance > 0.1:
                self.get_logger().debug(f'Расстояние до морковки: {distance:.2f}')
            
        except (LookupException, ConnectivityException, ExtrapolationException) as e:
            self.get_logger().warning(f'Не удалось получить трансформацию: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = TurtleTFListener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
