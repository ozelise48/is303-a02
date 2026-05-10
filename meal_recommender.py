"""
Elise Osmun
IS 303 - A02

Meal recommender: this program suggests a meal 
based on time of day, dietary preference, and budget

Inputs: 
- time of day (string)
- diet preferences (string)
- budget (string)

Processes:
- validations
- figure out each preference and then give outcome based on each preference

Outputs:
- meal suggestions

"""

# meal options
morn_vegi_meal1 = "greek yogurt with honey and granola"
morn_vegi_meal2 = "spinach and feta omelette with avocado toast"
morn_vegi_meal3 = "truffle mushroom crepes"
morn_veg_meal1 = "oatmilk and berry protein shake"
morn_veg_meal2 = "tofu scramble with sautéed veggies and sourdough"
morn_veg_meal3 = "smoked carrot Lox platter with cashew cream"
morn_norm_meal1 = "bacon and eggs burrito"
morn_norm_meal2 = "classic eggs benedict"
morn_norm_meal3 = "steak and eggs"

aft_vegi_meal1 = "caprese salad wrap"
aft_vegi_meal2 = "halloumi and roasted pepper panini"
aft_vegi_meal3 = "artisan four-cheese truffle pizza"
aft_veg_meal1 = "hummus and veggie pita with falafel"
aft_veg_meal2 = "buddha bowl with quinoa, chickpeas, and tahini"
aft_veg_meal3 = "roasted cauliflower steaks with romesco sauce"
aft_norm_meal1 = "turkey and provolone sandwich"
aft_norm_meal2 = "chicken caesar salad"
aft_norm_meal3 = "pork taco salad"

eve_vegi_meal1 = "bean and corn quesadilla"
eve_vegi_meal2 = "eggplant parmesan"
eve_vegi_meal3 = "mushroom risotto with shaved parmesan"
eve_veg_meal1 = "red lentil dahl with rice"
eve_veg_meal2 = "thai green curry with tofu and snap peas"
eve_veg_meal3 = "miso-glazed king oyster mushrooms and wild rice"
eve_norm_meal1 = "beef or chicken street tacos"
eve_norm_meal2 = "pan-seared salmon with asparagus"
eve_norm_meal3 = "filet mignon with red wine reduction"

# inputs
time_of_day = input("Is it morning, afternoon, or evening? ").lower()
diet_pref = input("Are you vegitarian or vegan? If neither, type omnivore. ").lower()
budget = input("What does your budget look like? <$10, $11-25, >$26 ")

# validations
is_valid = True 

if time_of_day != "morning" and time_of_day != "afternoon" and time_of_day != "evening":
    print("Your time of day is invalid, please enter morning, afternoon or evening.")
    is_valid = False

if diet_pref != "vegan" and diet_pref != "vegitarian" and diet_pref != "omnivore":
    print("Your chosen diet is invalid, please enter vegitarian, vegan, or omnivore.")
    is_valid = False

if budget != "<$10" and budget != "$11-25" and budget != ">$26":
    print("Your budget is invalid, please enter <$10, $11-25, or >$26.")
    is_valid = False

# reccomendations
if is_valid:
    # morning section
    if time_of_day == "morning":
        if diet_pref == "vegan":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_veg_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_veg_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_veg_meal3}")
        elif diet_pref == "vegitarian":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have {morn_vegi_meal1}")
            elif budget == "$11-25":
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_vegi_meal2}")
            else:
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_vegi_meal3}")
        elif diet_pref == "omnivore":
            if budget == "<$10":
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_norm_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_norm_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {morn_norm_meal3}")

    # afternoon section
    elif time_of_day == "afternoon":
        if diet_pref == "vegan":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_veg_meal1}")
            elif budget == "$11-25":
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_veg_meal2}")
            else:
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_veg_meal3}")
        elif diet_pref == "vegitarian":
            if budget == "<$10":
                 print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_vegi_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_vegi_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_vegi_meal3}")
        elif diet_pref == "omnivore":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_norm_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_norm_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {aft_norm_meal3}")

    # evening section
    elif time_of_day == "evening":
        if diet_pref == "vegan":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_veg_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_veg_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_veg_meal3}")
        elif diet_pref == "vegitarian":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_vegi_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_vegi_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_vegi_meal3}")
        elif diet_pref == "omnivore":
            if budget == "<$10":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_norm_meal1}")
            elif budget == "$11-25":
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_norm_meal2}")
            else:
                print(f"As a(n) {diet_pref} with a budget of {budget} you could have a {eve_norm_meal3}")