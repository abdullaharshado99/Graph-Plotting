import cv2 as cv

img = cv.imread('data/graph.jpeg', 1)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

_, thres = cv.threshold(gray, 127, 255, cv.THRESH_BINARY)

contours, _ = cv.findContours(thres, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)

print(f"{contours=}")

cv.drawContours(img, contours, -1, (0, 255, 0), 3)

cv.imshow('Counters', img)
cv.waitKey(0)
cv.destroyAllWindows()


# import cv2
# import numpy as np
#
#
# def detect_graph_slopes(image_path):
#     # Load image
#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return None, None, None
#
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     height, width = gray.shape
#
#     # Step 1: Detect graph axes
#     # Apply adaptive thresholding
#     thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#                                    cv2.THRESH_BINARY_INV, 11, 2)
#
#     # Detect lines using Hough Transform
#     lines = cv2.HoughLinesP(thresh, 1, np.pi / 180, threshold=150,
#                             minLineLength=min(height, width) // 3,
#                             maxLineGap=20)
#
#     # Find X and Y axes (longest horizontal and vertical lines)
#     x_axis = None
#     y_axis = None
#     max_horizontal = 0
#     max_vertical = 0
#
#     for line in lines:
#         x1, y1, x2, y2 = line[0]
#         length = np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
#
#         # Check for horizontal line (X-axis candidate)
#         if abs(y1 - y2) < 5:  # Nearly horizontal
#             if abs(x1 - x2) > max_horizontal:
#                 max_horizontal = abs(x1 - x2)
#                 x_axis = line[0]
#
#         # Check for vertical line (Y-axis candidate)
#         if abs(x1 - x2) < 5:  # Nearly vertical
#             if abs(y1 - y2) > max_vertical:
#                 max_vertical = abs(y1 - y2)
#                 y_axis = line[0]
#
#     if x_axis is None or y_axis is None:
#         print("Could not detect graph axes")
#         return None, None, None
#
#     # Step 2: Define graph area (inside axes)
#     x_axis_y = x_axis[1]  # Y position of X-axis
#     y_axis_x = y_axis[0]  # X position of Y-axis
#
#     graph_area = {
#         'x_min': y_axis_x + 5,  # Right of Y-axis
#         'x_max': width - 5,  # Left margin
#         'y_min': 5,  # Top margin
#         'y_max': x_axis_y - 5  # Above X-axis
#     }
#
#     # Step 3: Process only the graph area
#     # Create mask for graph area
#     mask = np.zeros_like(gray)
#     cv2.rectangle(mask,
#                   (graph_area['x_min'], graph_area['y_min']),
#                   (graph_area['x_max'], graph_area['y_max']),
#                   255, thickness=-1)
#
#     # Apply mask to thresholded image
#     masked = cv2.bitwise_and(thresh, mask)
#
#     # Find contours in the graph area only
#     contours, _ = cv2.findContours(masked, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#
#     if not contours:
#         print("No contours found in graph area")
#         return None, None, None
#
#     # Find the largest contour (assuming this is the graph line)
#     largest_contour = max(contours, key=cv2.contourArea)
#
#     # Approximate the contour to reduce points
#     epsilon = 0.001 * cv2.arcLength(largest_contour, True)
#     approx = cv2.approxPolyDP(largest_contour, epsilon, True)
#     points = [point[0] for point in approx]
#     points = np.array(points)
#
#     # Sort points by x-coordinate
#     points = points[points[:, 0].argsort()]
#
#     # Step 4: Calculate slopes between consecutive points
#     slopes = []
#     for i in range(1, len(points)):
#         x1, y1 = points[i - 1]
#         x2, y2 = points[i]
#
#         # Only process if both points are within graph area
#         if (graph_area['x_min'] <= x1 <= graph_area['x_max'] and
#                 graph_area['y_min'] <= y1 <= graph_area['y_max'] and
#                 graph_area['x_min'] <= x2 <= graph_area['x_max'] and
#                 graph_area['y_min'] <= y2 <= graph_area['y_max']):
#
#             if x2 - x1 != 0:  # Avoid division by zero
#                 slope = (y2 - y1) / (x2 - x1)
#                 slopes.append({
#                     'start': (x1, y1),
#                     'end': (x2, y2),
#                     'slope': slope,
#                     'length': np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
#                 })
#
#     # Filter out very small segments
#     min_segment_length = 10
#     slopes = [s for s in slopes if s['length'] > min_segment_length]
#
#     # Step 5: Draw results
#     output_img = img.copy()
#
#     # Draw graph area boundary
#     cv2.rectangle(output_img,
#                   (graph_area['x_min'], graph_area['y_min']),
#                   (graph_area['x_max'], graph_area['y_max']),
#                   (0, 255, 255), 2)
#
#     # Draw the graph line
#     cv2.drawContours(output_img, [approx], -1, (0, 255, 0), 2)
#
#     # Draw slope segments and annotations
#     for slope_data in slopes:
#         x1, y1 = slope_data['start']
#         x2, y2 = slope_data['end']
#
#         cv2.line(output_img, (x1, y1), (x2, y2), (255, 0, 0), 2)
#         cv2.circle(output_img, (x1, y1), 4, (0, 0, 255), -1)
#         cv2.circle(output_img, (x2, y2), 4, (0, 0, 255), -1)
#
#         mid_x = (x1 + x2) // 2
#         mid_y = (y1 + y2) // 2
#
#         cv2.putText(output_img, f"({x1},{y1})", (x1, y1 - 10),
#                     cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
#         cv2.putText(output_img, f"m={slope_data['slope']:.2f}",
#                     (mid_x, mid_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1)
#
#     return output_img, slopes, graph_area
#
#
# # Example usage
# output_image, slopes, graph_area = detect_graph_slopes("data/graph.jpeg")
# if output_image is not None:
#     cv2.imwrite("annotated_graph.png", output_image)
#     print(f"Detected {len(slopes)} slope segments")
#     print("Graph area boundaries:", graph_area)
# else:
#     print("Failed to process the image")



