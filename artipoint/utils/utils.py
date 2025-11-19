import numpy as np
import cv2


def estimate_motion_blur(image):
    """
    Estimate the amount of motion blur in an image using Laplacian variance.
    
    Parameters:
        image (np.ndarray): Input image (grayscale or color)
    
    Returns:
        float: Blur amount (lower = more blur, higher = less blur)
    """
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image

    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    variance = laplacian.var()
    return variance


# def distance_rotation_filtering():
#     dist = np.linalg.norm(
#         np.array(self.camera_poses[frame_idx][:3, 3]) - np.array(prev_keyframe_pose[:3, 3])
#         )
#         T = np.linalg.inv(prev_keyframe_pose) @ self.camera_poses[frame_idx]
#         rot_mag = get_rotation_magnitude(T)
    

def get_rotation_magnitude(T: np.ndarray) -> float:
    R = T[:3, :3]
    trace = np.trace(R)
    theta = np.arccos(np.clip((trace - 1) / 2, -1.0, 1.0))  # Clip to avoid numerical issues
    return theta  # in radians