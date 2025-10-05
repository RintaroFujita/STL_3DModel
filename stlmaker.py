# ==========================================================
# Step 1: Import required libraries
# ※ If numpy-stl is not installed, run pip install numpy-stl in terminal/command prompt
# ==========================================================
import numpy as np
from stl import mesh
import os
import math

# ==========================================================
# ▼▼▼ Parameters ▼▼▼
# ==========================================================

# --- Overall dish shape ---
dish_radius = 50.0        # Overall dish radius (mm)
dish_base_thickness = 3.0 # Thickness of the lowest part of the dish (mm)
dish_edge_height = 8.0    # Height of dish edge in Z-axis direction (mm, relative to base_thickness)

# --- Central mountain shape ---
mountain_height = 5.0     # Height of central mountain peak in Z-axis direction (mm, relative to base_thickness)
mountain_base_radius = 15.0 # Radius of central mountain base (mm)
                                # ※ Set larger than hole radius and smaller than dish radius

# --- Incense hole size ---
incense_hole_diameter = 1.0 # Diameter of hole for inserting incense (mm)

# --- Surface texture ---
side_wave_frequency = 80    # Number of side grooves (ribs)
side_wave_amplitude = 0.8   # Depth of side grooves (0 for no grooves)
total_twist_degrees = 30.0    # Total twist angle in degrees

# --- Resolution ---
radial_segments = 150       # Number of radial segments
points_per_layer = 300      # Number of circumferential segments (smoothness)

# --- Save settings ---
# Create 'STL_Generated' folder in the location where the script is executed and save
output_dir = 'STL_Generated'
file_name = 'fixed_twisted_incense_holder.stl'

# ==========================================================
# ▲▲▲ End of parameters ▲▲▲
# ==========================================================

# ----------------------------------------------------------
# --- Main program (improved method to generate mesh from surface) ---
# ----------------------------------------------------------

# Create save directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)
save_path = os.path.join(output_dir, file_name)

incense_hole_radius = incense_hole_diameter / 2.0
total_twist_radians = math.radians(total_twist_degrees)

# Determine overall maximum height (for twist calculation)
overall_max_z = dish_base_thickness + max(dish_edge_height, mountain_height)

# --- 1. Pre-calculate all vertices for top and bottom surfaces ---
print("Generating vertex grid...")
top_vertices = []
bottom_vertices = []

for i in range(radial_segments + 1):
    # Calculate radial position
    r_progress = i / radial_segments
    base_r = incense_hole_radius + (dish_radius - incense_hole_radius) * r_progress
    
    # Calculate Z coordinate (height) of top surface at this radius
    relative_z = 0
    if base_r <= mountain_base_radius:
        mountain_shape_progress = (mountain_base_radius - base_r) / (mountain_base_radius - incense_hole_radius) if mountain_base_radius > incense_hole_radius else 0
        relative_z = mountain_height * math.cos((1 - mountain_shape_progress) * math.pi / 2)
    else:
        dish_shape_progress = (base_r - mountain_base_radius) / (dish_radius - mountain_base_radius) if dish_radius > mountain_base_radius else 0
        relative_z = dish_edge_height * math.sin(dish_shape_progress * math.pi / 2)
    
    top_z = dish_base_thickness + relative_z
    bottom_z = 0.0 # 底面はフラット

    # List of vertices corresponding to this radius (circumference)
    top_row = []
    bottom_row = []
    
    for j in range(points_per_layer):
        angle = 2 * math.pi * j / points_per_layer
        
        # Calculate side wave pattern (outermost circumference only)
        r_offset = 0
        if i == radial_segments and side_wave_amplitude != 0:
            r_offset = side_wave_amplitude * math.sin(angle * side_wave_frequency)
        final_r = base_r + r_offset

        # --- Top surface vertices (apply twist based on Z coordinate) ---
        twist_angle = (top_z / overall_max_z) * total_twist_radians if overall_max_z > 0 else 0
        x_top = final_r * math.cos(angle + twist_angle)
        y_top = final_r * math.sin(angle + twist_angle)
        top_row.append(np.array([x_top, y_top, top_z]))

        # --- Bottom surface vertices (no twist) ---
        x_bottom = final_r * math.cos(angle)
        y_bottom = final_r * math.sin(angle)
        bottom_row.append(np.array([x_bottom, y_bottom, bottom_z]))

    top_vertices.append(top_row)
    bottom_vertices.append(bottom_row)

# --- 2. Generate mesh (triangles) from vertex grid ---
print("Generating mesh...")
all_triangles = []

# Generate top and bottom surface meshes
for i in range(radial_segments):
    for j in range(points_per_layer):
        j_next = (j + 1) % points_per_layer
        
        # Divide top surface quadrangle into two triangles
        p_top1 = top_vertices[i][j]
        p_top2 = top_vertices[i+1][j]
        p_top3 = top_vertices[i+1][j_next]
        p_top4 = top_vertices[i][j_next]
        all_triangles.extend([[p_top1, p_top2, p_top3], [p_top1, p_top3, p_top4]])

        # Divide bottom surface quadrangle into two triangles (adjust vertex order so normal points downward)
        p_bot1 = bottom_vertices[i][j]
        p_bot2 = bottom_vertices[i+1][j]
        p_bot3 = bottom_vertices[i+1][j_next]
        p_bot4 = bottom_vertices[i][j_next]
        all_triangles.extend([[p_bot1, p_bot3, p_bot2], [p_bot1, p_bot4, p_bot3]])

# Generate side surface meshes (outer and inner circumference)
for j in range(points_per_layer):
    j_next = (j + 1) % points_per_layer

    # Outer side surface
    p_out_top1 = top_vertices[radial_segments][j]
    p_out_top2 = top_vertices[radial_segments][j_next]
    p_out_bot1 = bottom_vertices[radial_segments][j]
    p_out_bot2 = bottom_vertices[radial_segments][j_next]
    all_triangles.extend([[p_out_bot1, p_out_top1, p_out_top2], [p_out_bot1, p_out_top2, p_out_bot2]])

    # Inner (hole) side surface (adjust vertex order so normal points inward)
    p_in_top1 = top_vertices[0][j]
    p_in_top2 = top_vertices[0][j_next]
    p_in_bot1 = bottom_vertices[0][j]
    p_in_bot2 = bottom_vertices[0][j_next]
    all_triangles.extend([[p_in_bot1, p_in_top2, p_in_top1], [p_in_bot1, p_in_bot2, p_in_top2]])


# --- 3. Create and save STL file ---
print("Building STL file...")
triangles_np = np.array(all_triangles)
holder_mesh = mesh.Mesh(np.zeros(triangles_np.shape[0], dtype=mesh.Mesh.dtype))
holder_mesh.vectors = triangles_np
holder_mesh.save(save_path)

print("----------------------------------------")
print(f"✅ Complete: STL file {save_path} has been saved.")
print("----------------------------------------")