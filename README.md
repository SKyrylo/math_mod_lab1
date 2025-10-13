## Mathematical Modelling — Projectile Motion with Air Drag

This project simulates the 2D flight of a spherical object thrown at an angle to the horizon. It visualizes multiple trajectories:
- No air resistance
- Linear drag only
- Quadratic drag only
- Combined linear + quadratic drag

The plot is shown with non-dimensional axes to make different parameter choices comparable.

### Requirements
- Python 3.10+ (recommended)
- Dependencies listed in `requirements.txt`: `matplotlib`, `scipy`, `numpy`

### Installation
On Windows PowerShell:

```powershell
# From the project root
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS/Linux (if desired):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Quick Start (run with defaults)
The default parameters are defined in `main.py`. To run and see the plot:

```powershell
python main.py
```

You should see a Matplotlib window with four trajectories and a legend.

### Configuring the Simulation
Edit the block under `if __name__ == "__main__":` in `main.py` to change inputs:

- **radius**: object radius in meters (float), e.g. `0.07`
- **velocity**: initial speed in m/s (float), e.g. `60`
- **angle**: throw angle in degrees (int/float), e.g. `45`
- **material**: string key for density selection (see list below), e.g. `"steel"`
- **a_custom / b_custom**: optional custom drag coefficients; set to `None` to auto-compute from `radius`, `velocity`, and `material`.

Example section in `main.py` you can modify:

```python
radius = 0.07  # meters
velocity = 60  # m/s
angle = 45     # degrees
object = Object(radius, velocity, angle, "steel")

# Optional: override drag coefficients (set to float or keep None)
a_custom = None
b_custom = None

main(object, (a_custom, b_custom))
```

### What the Script Produces
- A plot titled "Flight Trajectories Of a Thrown Object"
- X and Y axes are non-dimensionalized
- Legend entries:
  - No drag included (green)
  - Linear Drag (orange)
  - Quadratic Drag (blue)
  - Both Drag Components (red)

### Available Materials
Use one of the following keys for the `material` argument when creating `Object` in `main.py`:

`air`, `rubber`, `aluminum`, `silver`, `cast_iron`, `quartz`, `tin`, `titanium`, `steel`, `nickel`, `gold`, `copper`

If an unknown material is provided, the code will raise a `ValueError` listing the available options.

### Advanced Usage (as a module)
You can also import and call the API from another script or a notebook:

```python
from object import Object
from main import main

obj = Object(radius=0.05, velocity=50, angle=35, material="aluminum")
main(obj, (None, None))  # auto-compute drag coefficients
```

### Notes & Tips
- Ensure you have an interactive backend for Matplotlib (the defaults on desktop Python typically work). If running headless, you may need to switch to a non-interactive backend or save figures to files.
- Angles are configured in `main.py` using degrees.
- If you set `a_custom` or `b_custom` to non-`None` values, those will be used directly in the drag model.

### Troubleshooting
- If no window appears, confirm your virtual environment is activated and that `matplotlib` installed correctly.
- If you get a `ValueError` about materials, use one of the keys listed above.
- If the script exits without plotting, check for typos in your edits to `main.py` and re-run.
