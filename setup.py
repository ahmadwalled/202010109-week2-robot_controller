from setuptools import setup

package_name = 'robot_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ahmad',
    maintainer_email='ahmad@example.com',
    description='Robot Controller Package - Week 2 Project',
    license='MIT',
    entry_points={
        'console_scripts': [
            'status_publisher = robot_controller.robot_status_publisher:main',
            'command_subscriber = robot_controller.robot_command_subscriber:main',
            'velocity_publisher = robot_controller.velocity_publisher:main',
        ],
    },
)
