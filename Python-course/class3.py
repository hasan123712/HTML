name = input("Enter ur name, Agent: ")
gadget = input("Enter ur favorite gadget: ")
agent_number = 7
speed_rating = 11.5
mission_count = 12
height_cm = 170.0
is_active = True
print(type(name))
print(type(gadget))
print(type(agent_number))
print(type(speed_rating))
print(type(mission_count))
print(type(height_cm))
print(type(is_active))
agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)
print(type(agent_number_text))
print(type(mission_count_text))
print(type(speed_rating_text))
print(type(status_text))
first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three + last_letter
print(first_three)
print(last_letter)
print(code_name)
reversed_gadget = gadget[::-1]
print(reversed_gadget)
badge_line_1 = "AGENT " + code_name.upper()
badge_line_2 = "ID: " + agent_number_text + " | MISSIONS: " + mission_count_text
badge_line_3 = "SPEED: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)