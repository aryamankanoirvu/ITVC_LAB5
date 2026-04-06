# A simple code explaining what is life

life = {
    "definition": "The condition that distinguishes living organisms from non-living matter",
    "characteristics": [
        "Organization: Complex structures with cells",
        "Metabolism: Converting energy and nutrients",
        "Growth: Increase in size and complexity",
        "Reproduction: Creating new living organisms",
        "Response: Reacting to environmental stimuli",
        "Homeostasis: Maintaining stable internal conditions",
        "Evolution: Adapting over generations"
    ],
    "examples": ["humans", "animals", "plants", "bacteria", "fungi"]
}

print("What is Life?")
print("=" * 40)
print(f"Definition: {life['definition']}\n")
print("Key Characteristics:")
for characteristic in life['characteristics']:
    print(f"  • {characteristic}")
print(f"\nExamples: {', '.join(life['examples'])}")
