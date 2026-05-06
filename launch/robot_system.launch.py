#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Аргумент для выбора режима
    mode_arg = DeclareLaunchArgument(
        'mode',
        default_value='slow',
        description='Режим: fast (20 Гц, порог 50) или slow (5 Гц, порог 150)'
    )
    
    mode = LaunchConfiguration('mode')
    
    # Узел-публикатор с параметрами, зависящими от mode
    # Используем Node с параметрами, которые будут подставлены позже
    from launch.actions import OpaqueFunction
    
    def launch_setup(context):
        mode_value = context.perform_substitution(mode)
        
        if mode_value == 'fast':
            pub_node = Node(
                package='super_Loginov_MA_2026_study_pkg',
                executable='even_number_publisher',
                name='even_pub',
                output='screen',
                parameters=[{
                    'publish_frequency': 20.0,
                    'overflow_threshold': 50,
                    'topic_name': 'even_numbers_fast'
                }],
            )
        else:  # slow
            pub_node = Node(
                package='super_Loginov_MA_2026_study_pkg',
                executable='even_number_publisher',
                name='even_pub',
                output='screen',
                parameters=[{
                    'publish_frequency': 5.0,
                    'overflow_threshold': 150,
                    'topic_name': 'even_numbers_slow'
                }],
            )
        
        listener_node = Node(
            package='super_Loginov_MA_2026_study_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen',
        )
        
        return [pub_node, listener_node]
    
    return LaunchDescription([
        mode_arg,
        OpaqueFunction(function=launch_setup),
    ])
