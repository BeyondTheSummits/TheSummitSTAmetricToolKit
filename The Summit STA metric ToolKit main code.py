#The Summit STA metric ToolKit
import STA_areas
import STA_perimeters
import STA_volumes
import STA_surface_areas
import STA_pythagoras
import STA_trigonometry
import STA_statistics
import STA_conversions
import STA_finances
import STA_probability
import STA_algebra

print("==============================")
print("The Summit STA Metric ToolKit")
print("==============================")
print("")
print("MENU")
print("")
print("000. Exit")
print("")
print("AREAS")
print("1. Area Rectangle")
print("2. Area Triangle")
print("3. Area Circle")
print("4. Area Square")
print("5. Area Parallelogram")
print("6. Area Trapezium")
print("7. Area Rhombus")
print("8. Area Kite")
print("9. Area Regular Polygon")
print("")
print("PERIMETERS")
print("10. Perimeter Rectangle")
print("11. Perimeter Triangle")
print("12. Circumference Circle")
print("13. Perimeter Square")
print("14. Perimeter Parallelogram")
print("15. Perimeter Trapezium")
print("16. Perimeter Rhombus")
print("17. Perimeter Kite")
print("18. Perimeter Regular Polygon")
print("")
print("VOLUMES")
print("19. Volume Cube")
print("20. Volume Cuboid")
print("21. Volume Sphere")
print("22. Volume Cylinder")
print("23. Volume Cone")
print("24. Volume Hemisphere")
print("25. Volume Pyramid")
print("26. Volume Prism")
print("")
print("SURFACE AREAS")
print("27. Surface Area Cube")
print("28. Surface Area Cuboid")
print("29. Surface Area Sphere")
print("30. Surface Area Cylinder")
print("31. Surface Area Cone")
print("32. Surface Area Hemisphere")
print("33. Surface Area Pyramid")
print("34. Surface Area Prism")
print("")
print("PYTHAGORAS")
print("35. Hypotenuse")
print("36. Missing Side")
print("")
print("TRIGONOMETRY")
print("37. Angle From Sine")
print("38. Angle From Cosine")
print("39. Angle From Tangent")
print("40. Opposite From Sine")
print("41. Adjacent From Cosine")
print("42. Opposite From Tangent")
print("43. Hypotenuse From Sine")
print("44. Hypotenuse From Cosine")
print("")
print("STATISTICS")
print("45. Mean")
print("46. Median")
print("47. Mode")
print("48. Range")
print("49. Sum")
print("50. Count")
print("51. Minimum")
print("52. Maximum")
print("")
print("CONVERSIONS - LENGTH")
print("53. Millimetres to Centimetres")
print("54. Centimetres to Millimetres")
print("55. Centimetres to Metres")
print("56. Metres to Centimetres")
print("57. Metres to Kilometres")
print("58. Kilometres to Metres")
print("")
print("CONVERSIONS - WEIGHT")
print("59. Milligrams to Grams")
print("60. Grams to Milligrams")
print("61. Grams to Kilograms")
print("62. Kilograms to Grams")
print("63. Kilograms to Tonnes")
print("64. Tonnes to Kilograms")
print("65. Kilograms to Pounds")
print("66. Pounds to Kilograms")
print("")
print("CONVERSIONS - TEMPERATURE")
print("67. Celsius to Fahrenheit")
print("68. Fahrenheit to Celsius")
print("69. Celsius to Kelvin")
print("70. Kelvin to Celsius")
print("71. Fahrenheit to Kelvin")
print("72. Kelvin to Fahrenheit")
print("")
print("CONVERSIONS - TIME")
print("73. Seconds to Minutes")
print("74. Minutes to Seconds")
print("75. Minutes to Hours")
print("76. Hours to Minutes")
print("77. Hours to Days")
print("78. Days to Hours")
print("")
print("FINANCE")
print("79. Percentage")
print("80. Percentage Increase")
print("81. Percentage Decrease")
print("82. Profit")
print("83. Loss")
print("84. VAT")
print("85. Discount")
print("86. Markup")
print("87. Markdown")
print("88. Break Even")
print("")
print("PROBABILITY")
print("89. Probability")
print("90. Probability Percentage")
print("91. Dice Probability")
print("92. Coin Probability")
print("93. Permutations")
print("94. Combinations")
print("")
print("ALGEBRA")
print("95. Powers")
print("96. Square Root")
print("97. Cube Root")
print("98. Logarithm")
print("99. Linear Equation")
print("100. Factorial")
print("")
menu = {
    "1": STA_areas.area_rectangle,
    "2": STA_areas.area_triangle,
    "3": STA_areas.area_circle,
    "4": STA_areas.area_square,
    "5": STA_areas.area_parallelogram,
    "6": STA_areas.area_trapezium,
    "7": STA_areas.area_rhombus,
    "8": STA_areas.area_kite,
    "9": STA_areas.area_regular_polygon,
    "10": STA_perimeters.perimeter_rectangle,
    "11": STA_perimeters.perimeter_triangle,
    "12": STA_perimeters.circumference_circle,
    "13": STA_perimeters.perimeter_square,
    "14": STA_perimeters.perimeter_parallelogram,
    "15": STA_perimeters.perimeter_trapezium,
    "16": STA_perimeters.perimeter_rhombus,
    "17": STA_perimeters.perimeter_kite,
    "18": STA_perimeters.perimeter_regular_polygon,
    "19": STA_volumes.volume_cube,
    "20": STA_volumes.volume_cuboid,
    "21": STA_volumes.volume_sphere,
    "22": STA_volumes.volume_cylinder,
    "23": STA_volumes.volume_cone,
    "24": STA_volumes.volume_hemisphere,
    "25": STA_volumes.volume_pyramid,
    "26": STA_volumes.volume_prism,

    "27": STA_surface_areas.surface_area_cube,
    "28": STA_surface_areas.surface_area_cuboid,
    "29": STA_surface_areas.surface_area_sphere,
    "30": STA_surface_areas.surface_area_cylinder,
    "31": STA_surface_areas.surface_area_cone,
    "32": STA_surface_areas.surface_area_hemisphere,
    "33": STA_surface_areas.surface_area_pyramid,
    "34": STA_surface_areas.surface_area_prism,

    "35": STA_pythagoras.hypotenuse,
    "36": STA_pythagoras.missing_side,

    "37": STA_trigonometry.angle_from_sine,
    "38": STA_trigonometry.angle_from_cosine,
    "39": STA_trigonometry.angle_from_tangent,
    "40": STA_trigonometry.opposite_from_sine,
    "41": STA_trigonometry.adjacent_from_cosine,
    "42": STA_trigonometry.opposite_from_tangent,
    "43": STA_trigonometry.hypotenuse_from_sine,
    "44": STA_trigonometry.hypotenuse_from_cosine,

    "45": STA_statistics.mean,
    "46": STA_statistics.median,
    "47": STA_statistics.mode,
    "48": STA_statistics.range_numbers,
    "49": STA_statistics.sum_numbers,
    "50": STA_statistics.count_numbers,
    "51": STA_statistics.minimum,
    "52": STA_statistics.maximum,

    "53": STA_conversions.mm_to_cm,
    "54": STA_conversions.cm_to_mm,
    "55": STA_conversions.cm_to_m,
    "56": STA_conversions.m_to_cm,
    "57": STA_conversions.m_to_km,
    "58": STA_conversions.km_to_m,

    "59": STA_conversions.mg_to_g,
    "60": STA_conversions.g_to_mg,
    "61": STA_conversions.g_to_kg,
    "62": STA_conversions.kg_to_g,
    "63": STA_conversions.kg_to_tonnes,
    "64": STA_conversions.tonnes_to_kg,
    "65": STA_conversions.kg_to_lb,
    "66": STA_conversions.lb_to_kg,

    "67": STA_conversions.celsius_to_fahrenheit,
    "68": STA_conversions.fahrenheit_to_celsius,
    "69": STA_conversions.celsius_to_kelvin,
    "70": STA_conversions.kelvin_to_celsius,
    "71": STA_conversions.fahrenheit_to_kelvin,
    "72": STA_conversions.kelvin_to_fahrenheit,

    "73": STA_conversions.seconds_to_minutes,
    "74": STA_conversions.minutes_to_seconds,
    "75": STA_conversions.minutes_to_hours,
    "76": STA_conversions.hours_to_minutes,
    "77": STA_conversions.hours_to_days,
    "78": STA_conversions.days_to_hours,

    "79": STA_finances.percentage,
    "80": STA_finances.percentage_increase,
    "81": STA_finances.percentage_decrease,
    "82": STA_finances.profit,
    "83": STA_finances.loss,
    "84": STA_finances.vat,
    "85": STA_finances.discount,
    "86": STA_finances.markup,
    "87": STA_finances.markdown,
    "88": STA_finances.break_even,

    "89": STA_probability.probability,
    "90": STA_probability.probability_percentage,
    "91": STA_probability.dice_probability,
    "92": STA_probability.coin_probability,
    "93": STA_probability.permutations,
    "94": STA_probability.combinations,

    "95": STA_algebra.powers,
    "96": STA_algebra.square_root,
    "97": STA_algebra.cube_root,
    "98": STA_algebra.logarithm,
    "99": STA_algebra.linear_equation,
    "100": STA_algebra.factorial
}

choice = input("Choose a calculation: ")

if choice == "000":
    print("Thank you for using The Summit STA Metric ToolKit. You can always come back.")

elif choice in menu:
    menu[choice]()

else:
    print("Invalid choice")