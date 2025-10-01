from engine.dual_ai import get_simple_response

print("Testing admin privilege features...")

features = [
    "turn on wifi",
    "turn off wifi",
    "enable bluetooth", 
    "disable bluetooth",
    "turn on airplane mode",
    "turn off airplane mode",
    "enable location",
    "disable location",
    "turn on camera",
    "turn off camera",
    "enable microphone",
    "disable microphone",
    "turn on hotspot",
    "turn off hotspot",
    "enable night light",
    "disable night light",
    "turn on energy saver",
    "turn off energy saver"
]

for feature in features:
    print(f"\nTesting: {feature}")
    result = get_simple_response(feature)
    print(f"Result: {result}")

print("\nAll admin tests completed!")