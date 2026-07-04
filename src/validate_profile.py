"""
Validation script for Ceramic Sintering thermal profiles.
Checks for excessive thermal ramp rates that cause thermal shock and cracking.
"""
import yaml
import sys
from typing import List, Dict, Any

class ThermalShockWarning(Warning):
    """Custom warning raised when ramp rates exceed the safe threshold for ceramics."""
    pass

def validate_sintering_cycle(yaml_filepath: str, max_ramp_rate: float = 2.0) -> bool:
    """
    Parses a sintering profile YAML and validates that no thermal ramp rates
    exceed the specified maximum rate.
    
    Args:
        yaml_filepath: Path to the YAML configuration file.
        max_ramp_rate: Maximum safe temperature change in Celsius per minute.
        
    Returns:
        bool: True if the profile is safe, False otherwise.
    """
    try:
        with open(yaml_filepath, 'r') as file:
            profile = yaml.safe_load(file)
            
        sintering_cycle = profile.get('sintering_cycle', [])
        is_safe = True
        
        print(f"Validating Profile: {profile.get('name', 'Unknown')}")
        print("-" * 65)
        
        for step in sintering_cycle:
            stage_name = step.get('stage', 'Unnamed Stage')
            ramp_rate = step.get('ramp_rate_c_per_min', 0.0)
            target = step.get('target_temperature_c', 0)
            
            # Check absolute value to account for both heating and cooling
            abs_ramp = abs(ramp_rate)
            
            if abs_ramp > max_ramp_rate:
                warning_msg = (
                    f"THERMAL SHOCK WARNING in '{stage_name}': "
                    f"Ramp rate of {abs_ramp}°C/min exceeds safe limit of {max_ramp_rate}°C/min."
                )
                print(f"[FAIL] {warning_msg}")
                is_safe = False
            else:
                print(f"[PASS] '{stage_name}' to {target}°C at {abs_ramp}°C/min is within safe limits.")
                
        print("-" * 65)
        return is_safe
        
    except FileNotFoundError:
        print(f"Error: File '{yaml_filepath}' not found.")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Error parsing YAML file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    import os
    # Default to the porcelain profile if executed directly
    base_dir = os.path.dirname(os.path.dirname(__file__))
    default_profile = os.path.join(base_dir, 'profiles', 'virtual_foundry_porcelain.yaml')
    
    success = validate_sintering_cycle(default_profile, max_ramp_rate=2.0)
    if success:
        print("Profile validation successful. Safe for ceramic processing.")
    else:
        print("Profile validation failed. Please adjust thermal ramp rates to prevent cracking.")
        sys.exit(1)
