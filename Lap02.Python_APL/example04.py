age = 20
is_registered = True

meets_age_requirment = age >=17

is_eligible = meets_age_requirment and is_registered
meets_any_requirment = meets_age_requirment or is_registered
not_registered = not is_registered

print("Meets age requirment:", meets_age_requirment)
print("Is registered:", is_registered)
print("Egilible to participate:", is_eligible)
print("Meets at least one requirment:", meets_any_requirment)
print("Not registered:", not_registered)

