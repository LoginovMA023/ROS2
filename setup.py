from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'super_Loginov_MA_2026_study_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*.launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vboxuser',
    maintainer_email='vboxuser@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
        entry_points={
        'console_scripts': [
            'time_printer = super_Loginov_MA_2026_study_pkg.time_printer:main',
            'even_number_publisher = super_Loginov_MA_2026_study_pkg.even_number_publisher:main',
            'overflow_listener = super_Loginov_MA_2026_study_pkg.overflow_listener:main',
	    'turtle_tf_broadcaster = super_Loginov_MA_2026_study_pkg.turtle_tf_broadcaster:main',
            'turtle_tf_listener = super_Loginov_MA_2026_study_pkg.turtle_tf_listener:main',
        ],
    },
)

