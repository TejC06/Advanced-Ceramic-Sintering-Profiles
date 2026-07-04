# Shrinkage Compensation Guide for Ceramic 3D Printing

When using metal or ceramic-filled filaments (like Virtual Foundry Porcelain), the green part (printed part) contains a significant amount of polymer binder. During the sintering process, this binder is burned away and the remaining ceramic particles fuse together, resulting in volumetric shrinkage.

To ensure your final sintered part meets the required dimensional tolerances, you must proactively scale the CAD model prior to slicing.

## 1. Understanding the Shrinkage Factor

Shrinkage is rarely perfectly isotropic due to the layer lines and printing orientation. 
Typically, you will experience:
- **X/Y Axis Shrinkage**: ~12-15%
- **Z Axis Shrinkage**: ~14-17% (often higher due to gravity settling during the hold phase).

*Always refer to the specific filament batch datasheet, as solid loading percentages dictate the exact shrinkage.*

## 2. Calculating the Scaling Factor

The formula to scale up your CAD model is:

`Scale Factor = 1 / (1 - (Shrinkage Percentage / 100))`

**Example:**
If your porcelain filament exhibits a 15% shrinkage:
`Scale Factor = 1 / (1 - 0.15) = 1 / 0.85 = 1.1764 (or 117.64%)`

## 3. Applying Scaling in Fusion 360

To maintain non-destructive workflows in Fusion 360:
1. Complete all modeling of your component at its final, true (sintered) dimensions.
2. Navigate to the **Solid** workspace -> **Modify** menu.
3. Select **Scale**.
4. Select your entire body/component.
5. Set the **Scale Type** to `Non-Uniform` if you need to apply different scaling to the Z-axis versus the X/Y axes.
6. Enter your calculated Scale Factors (e.g., `1.176` for X/Y and `1.19` for Z).
7. Export the scaled model as an STL/3MF for import into Bambu Studio.

> **Warning:** Do not apply tolerances for slip-fits or threaded holes *after* scaling. Design your true tolerances first, then scale the entire geometry mathematically.
