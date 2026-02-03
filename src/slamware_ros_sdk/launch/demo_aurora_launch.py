import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch_ros.actions import Node
from launch.substitutions import Command, LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    pkg_share = get_package_share_directory('slamware_ros_sdk')

    urdf_model_path = os.path.join(pkg_share, 'models', 'aurora_description.urdf')

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', str(urdf_model_path)])}],
    )

    ip_aurora_arg = DeclareLaunchArgument(
        'ip_address',
        default_value='192.168.11.1',
        description='IP Adress to connect with Slamtec Aurora'
    )

    aurora_node = Node(
        package='slamware_ros_sdk',
        executable='slamware_ros_sdk_server_node',
        parameters=[
            {'ip_address': LaunchConfiguration('ip_address'),
             'angle_compensate': True,
             'map_frame': 'aurora_map',
             'robot_frame': 'base_link',
             'odom_frame': 'odom',
             'laser_frame': 'laser',
             'imu_frame': 'imu_link',
             'camera_left': 'camera_left',
             'camera_right': 'camera_right',
             'robot_pose_pub_period': 0.05,
             'scan_pub_period': 0.1,
             'map_pub_period': 0.2,
             'imu_raw_data_period': 0.005,
             'lidar_data_clockwise': True,
             'no_preview_image': False,
             'raw_image_on': False}
        ],
        remappings=[
            ('/slamware_ros_sdk_server_node/scan', '/aurora/scan'),
            ('/slamware_ros_sdk_server_node/robot_pose', '/aurora/robot_pose'),
            ('/slamware_ros_sdk_server_node/odom', '/aurora/odom'),
            ('/slamware_ros_sdk_server_node/map', '/aurora/map'),
            ('/slamware_ros_sdk_server_node/map_metadata', '/aurora/map_metadata'),
            ('/slamware_ros_sdk_server_node/system_status', '/aurora/system_status'),
            ('/slamware_ros_sdk_server_node/relocalization_status', '/aurora/relocalization_status'),
            ('/slamware_ros_sdk_server_node/left_image_raw', '/aurora/left_image_raw'),
            ('/slamware_ros_sdk_server_node/right_image_raw', '/aurora/right_image_raw'),
            ('/slamware_ros_sdk_server_node/imu_raw_data', '/aurora/imu/data_raw'),
            ('/slamware_ros_sdk_server_node/point_cloud', '/aurora/point_cloud'),
            ('/slamware_ros_sdk_server_node/stereo_keypoints', '/aurora/stereo_keypoints'),
            ('/slamware_ros_sdk_server_node/depth_image_raw', '/aurora/depth_image_raw'),
            ('/slamware_ros_sdk_server_node/depth_image_colorized', '/aurora/depth_image_colorized'),
            ('/slamware_ros_sdk_server_node/semantic_segmentation', '/aurora/semantic_segmentation'),
            ('/slamware_ros_sdk_server_node/state', '/aurora/state'),
            ('/slamware_ros_sdk_server_node/set_map_update', '/aurora/set_map_update'),
            ('/slamware_ros_sdk_server_node/sync_map', '/aurora/sync_map'),
            ('/slamware_ros_sdk_server_node/clear_map', '/aurora/clear_map'),
            ('/slamware_ros_sdk_server_node/relocalization/cancel', '/aurora/relocalization/cancel'),
            ('/slamware_ros_sdk_server_node/set_map_localization', '/aurora/set_map_localization'),
        ]
    )

    static_odom2map_broadcaster = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_odom2map_broadcaster',
        arguments=['0', '0', '0', '0', '0', '0', 'aurora_map', 'odom']
    )

    return LaunchDescription([
        ip_aurora_arg,
        robot_state_publisher_node,
        static_odom2map_broadcaster,
        aurora_node
    ])

