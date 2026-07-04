# Release Notes: v1.0.0

## Virtual Foundry Porcelain Optimization

This release standardizes the 3D printing and post-processing (sintering) pipelines for advanced ceramic prototyping using consumer-grade hardware, specifically targeted at Virtual Foundry Porcelain filament.

### ✨ Key Features
- **Bambu Lab X1 Carbon Profile**: Engineered a custom `.yaml` profile tuning volumetric speed limits (4.0 mm³/s) and part cooling parameters to prevent green-part cracking.
- **Automated Thermal Shock Validation**: Introduced `validate_profile.py`, an automated CI/CD-style script that parses sintering cycles and throws custom `ThermalShockWarning` exceptions if temperature ramp rates exceed safe ceramic tolerances (>2.0°C/min).
- **Anisotropic Shrinkage Documentation**: Published `shrinkage_compensation_guide.md`, detailing the exact CAD-scaling math required to account for the 12-17% volumetric reduction during the binder burnout phase.
