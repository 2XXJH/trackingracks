import rospy
from sensor_msgs.msg import Image
import cv2
import os
import numpy as np
import sys

if __name__ == '__main__':
    print("Checkpoint 1")
    rospy.init_node('auto_rack_capture_system', anonymous=True)

    # -------------------------
    # DIRECTORIES ON ROBOT
    # -------------------------
    rack_dir = os.path.expanduser(
        '~/ros/src/jetmax_buildin_funcs/object_tracking/scripts/training_images/rack'
    )
    no_rack_dir = os.path.expanduser(
        '~/ros/src/jetmax_buildin_funcs/object_tracking/scripts/training_images/no_rack'
    )

    for d in [rack_dir, no_rack_dir]:
        if not os.path.exists(d):
            os.makedirs(d)

    print("Checkpoint 2 – waiting for one frame from camera")

    # use the working manufacturer topic here:
    image_topic = '/usb_cam/image_raw'
    # '/%s/image_result' % 'YOUR_ROS_NODE_NAME_HERE'
    # e.g. '/color_tracking/image_result'

    try:
        ros_image = rospy.wait_for_message(image_topic, Image, timeout=5.0)
    except rospy.ROSException:
        print("Timeout: no image received on", image_topic, "within 5 seconds.")
        sys.exit(1)

    print("Checkpoint 3 – got image")

    # Convert ROS Image -> OpenCV
    image = np.frombuffer(ros_image.data, dtype=np.uint8).reshape(
        ros_image.height, ros_image.width, 3
    )
    print("Checkpoint 4 – converted image")

    # Save file directly under rack_dir
    if False:
        cv2.imwrite(os.path.join(rack_dir, "frame_extracted.tiff"), image)
    else:
        cv2.imwrite(os.path.join(no_rack_dir, "frame_extracted.tiff"), image)

    print("Checkpoint 5 – saved frame_extracted.tiff")