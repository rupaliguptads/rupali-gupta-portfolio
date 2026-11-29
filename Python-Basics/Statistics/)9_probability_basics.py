# Probability Basics

# Example 1: Probability of getting a head in a coin toss

total_coin_outcomes = 2
favourable_coin_outcomes = 1

coin_probability = favourable_coin_outcomes / total_coin_outcomes

print("COIN TOSS")
print("Total Outcomes:", total_coin_outcomes)
print("Favourable Outcomes:", favourable_coin_outcomes)
print("Probability of getting Head:", coin_probability)

# Example 2: Probability of rolling a 4 on a fair die

total_dice_outcomes = 6
favourable_dice_outcomes = 1

dice_probability = favourable_dice_outcomes / total_dice_outcomes

print("\nDICE ROLL")
print("Total Outcomes:", total_dice_outcomes)
print("Favourable Outcomes:", favourable_dice_outcomes)
print("Probability of getting 4:", round(dice_probability, 4))

# Example 3: Probability of getting an even number on a die

even_outcomes = 3  # 2, 4, 6

even_probability = even_outcomes / total_dice_outcomes

print("Probability of getting an even number:", even_probability)
