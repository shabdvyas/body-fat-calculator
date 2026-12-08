"""Body Fat Calculator - estimate body-fat % with the US Navy method.
Stdlib only. Run: python3 body_fat_calculator.py [--demo]
"""
import sys, math

def navy_male(waist, neck, height):
    return 495 / (1.0324 - 0.19077 * math.log10(waist - neck) + 0.15456 * math.log10(height)) - 450

def navy_female(waist, hip, neck, height):
    return 495 / (1.29579 - 0.35004 * math.log10(waist + hip - neck) + 0.22100 * math.log10(height)) - 450

def verdict(pct, gender):
    table = {"male": [(6, "Essential fat"), (14, "Athletic"), (18, "Fit"), (25, "Average"), (99, "Above average")],
             "female": [(14, "Essential fat"), (21, "Athletic"), (25, "Fit"), (32, "Average"), (99, "Above average")]}
    for limit, label in table[gender]:
        if pct < limit: return label
    return "Above average"

def demo():
    pct = navy_male(85, 38, 175)
    print(f"\n📏 Male, waist 85cm, neck 38cm, height 175cm → Body fat: {pct:.1f}% ({verdict(pct, 'male')})")
    print("Demo: Navy method, male example")

def main():
    if "--demo" in sys.argv:
        demo(); return
    try:
        gender = input("Gender (male/female): ").strip().lower()
        height = float(input("Height (cm): "))
        waist = float(input("Waist (cm): "))
        neck = float(input("Neck (cm): "))
        if gender == "male":
            pct = navy_male(waist, neck, height)
        elif gender == "female":
            hip = float(input("Hip (cm): "))
            pct = navy_female(waist, hip, neck, height)
        else:
            print("Gender must be male or female."); return
        print(f"\n📏 Estimated body fat: {pct:.1f}% — {verdict(pct, gender)}")
        print("Note: an estimate only — a DEXA scan is more accurate.")
    except ValueError:
        print("Enter valid numbers in cm.")

if __name__ == "__main__":
    main()
