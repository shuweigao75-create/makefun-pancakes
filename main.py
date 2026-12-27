RECIPE = "Mix 2c flour:1½c buttermilk, 2tsp baking powder, ½tsp soda, 1 egg, pinch salt, just lumpy; rest 10min, fry medium-low, flip when bubbles pop and stay open, 1min more; fold in 1tsp lemon zest last."

with open("entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE + "\n")

print(RECIPE)
