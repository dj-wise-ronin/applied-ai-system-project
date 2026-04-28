import colorsys

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def get_luminance(r, g, b):
    # Standard relative luminance calculation for sRGB
    # Based on WCAG 2.0
    a = [v / 255.0 for v in (r, g, b)]
    a = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in a]
    return a[0] * 0.2126 + a[1] * 0.7152 + a[2] * 0.0722

def calculate_contrast(hex1, hex2):
    lum1 = get_luminance(*hex_to_rgb(hex1))
    lum2 = get_luminance(*hex_to_rgb(hex2))
    brightest = max(lum1, lum2)
    darkest = min(lum1, lum2)
    return (brightest + 0.05) / (darkest + 0.05)

class ContrastGuardrail:
    @staticmethod
    def validate(bg_hex, fg_hex, threshold=4.5):
        ratio = calculate_contrast(bg_hex, fg_hex)
        is_safe = ratio >= threshold
        return {
            "is_safe": is_safe,
            "ratio": round(ratio, 2),
            "threshold": threshold,
            "message": "PASS" if is_safe else f"FAIL: Contrast ratio {round(ratio, 2)} is below {threshold}"
        }

if __name__ == "__main__":
    # Test cases
    print(ContrastGuardrail.validate("#FFFFFF", "#000000")) # White on Black (High contrast)
    print(ContrastGuardrail.validate("#FFFFFF", "#CCCCCC")) # Light Grey on White (Low contrast)
