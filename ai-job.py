def eligibility():
 if age>=15 or skill>=3:
  return "eligible"
 else:
  return "not eligible"
age=int(input(""))
skill=int(input(""))
result=(age,skill)
print(result,eligibility())