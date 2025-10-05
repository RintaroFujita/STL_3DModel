# STL 3D Model Generator

A Python script that generates 3D STL models of twisted incense holders with customizable parameters.

## Features

- **Twisted Design**: Creates a unique twisted incense holder with customizable twist angle
- **Central Mountain**: Features a raised central area with configurable height and base radius
- **Surface Texture**: Optional side grooves/ribs for enhanced visual appeal
- **High Resolution**: Configurable mesh resolution for smooth surfaces
- **STL Export**: Generates ready-to-print STL files

## Requirements

- Python 3.6+
- numpy
- numpy-stl

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install numpy numpy-stl
```

## Usage

1. Open `stlmaker.py` in your preferred Python environment
2. Adjust the parameters in the script according to your needs (see Parameters section below)
3. Run the script:

```bash
python stlmaker.py
```

4. The generated STL file will be saved in the `STL_Generated` folder

## Parameters

### Overall Dish Shape
- `dish_radius`: Overall dish radius in mm (default: 50.0)
- `dish_base_thickness`: Thickness of the lowest part of the dish in mm (default: 3.0)
- `dish_edge_height`: Height of dish edge in Z-axis direction in mm (default: 8.0)

### Central Mountain Shape
- `mountain_height`: Height of central mountain peak in Z-axis direction in mm (default: 5.0)
- `mountain_base_radius`: Radius of central mountain base in mm (default: 15.0)

### Incense Hole
- `incense_hole_diameter`: Diameter of hole for inserting incense in mm (default: 1.0)

### Surface Texture
- `side_wave_frequency`: Number of side grooves/ribs (default: 80)
- `side_wave_amplitude`: Depth of side grooves (0 for no grooves) (default: 0.8)
- `total_twist_degrees`: Total twist angle in degrees (default: 30.0)

### Resolution
- `radial_segments`: Number of radial segments (default: 150)
- `points_per_layer`: Number of circumferential segments for smoothness (default: 300)

## Output

The script generates a twisted incense holder STL file with the following characteristics:
- Smooth curved surfaces with mathematical precision
- Twisted geometry that increases with height
- Central raised area for incense placement
- Optional decorative side grooves
- Ready for 3D printing

## File Structure

```
STL_3DModel/
├── stlmaker.py              # Main script
├── STL_Generated/           # Output directory (created automatically)
│   └── fixed_twisted_incense_holder.stl
└── README.md                # This file
```

## Customization Tips

- **For smoother surfaces**: Increase `radial_segments` and `points_per_layer`
- **For more dramatic twist**: Increase `total_twist_degrees`
- **For different hole sizes**: Adjust `incense_hole_diameter`
- **For no side texture**: Set `side_wave_amplitude` to 0
- **For different proportions**: Modify `dish_radius`, `mountain_base_radius`, and height parameters

## 3D Printing Notes

- The generated STL files are optimized for 3D printing
- Ensure your printer can handle the minimum wall thickness
- Consider the `dish_base_thickness` parameter for structural integrity
- The twisted design may require supports depending on your printer settings

## License

This project is open source and available under the MIT License.
