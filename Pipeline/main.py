import os
import cv2
import csv
import numpy as np
import matplotlib.pyplot as plt

# Load the image
image_path = '../data/graph.jpeg'  # Change this to your actual image file path
image = cv2.imread(image_path)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Blur the image to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Detect edges
edges = cv2.Canny(blurred, 50, 150)

# Find contours
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
graph_contour = max(contours, key=cv2.contourArea)

# Extract and sort contour points
points = graph_contour[:, 0, :]
points = points[np.argsort(points[:, 0])]

# Calculate slopes and collect coordinate data
slopes = []
coordinates = []
for i in range(1, len(points)):
    x1, y1 = points[i - 1]
    x2, y2 = points[i]
    if x2 != x1:
        slope = (y2 - y1) / (x2 - x1)
        slopes.append(slope)
        coordinates.append(((x1, y1), (x2, y2), slope))

# Annotate image and save points
annotated = image.copy()
annotated_points = []
for i, ((x1, y1), (x2, y2), slope) in enumerate(coordinates):
    if i % 50 == 0:
        cv2.line(annotated, (x1, y1), (x2, y2), (0, 255, 0), 1)
        cv2.putText(annotated, f"({x1},{y1})", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 0, 0), 1)
        cv2.putText(annotated, f"S:{slope:.2f}", (x1, y1 + 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 0, 255), 1)
    annotated_points.append([x1, y1, x2, y2, slope])

# Save annotated image
output_image_path = 'annotated_terrain_profile.png'
cv2.imwrite(output_image_path, annotated)
print(f"Annotated image saved as: {output_image_path}")

# Save coordinates and slopes to CSV
csv_path = 'extracted_slopes.csv'
with open(csv_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['x1', 'y1', 'x2', 'y2', 'slope'])
    for row in annotated_points:
        writer.writerow(row)
print(f"Slope data saved as: {csv_path}")

# Display the result
annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
plt.figure(figsize=(12, 6))
plt.imshow(annotated_rgb)
plt.title("Annotated Graph with Slopes")
plt.axis("off")
plt.show()
