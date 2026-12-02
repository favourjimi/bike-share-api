FREE_MINUTES = 5
RATE_PER_MINUTES = 0.25
DAILY_CAP = 15.00


def calculate_fee(minutes):
 if minutes < 0:
   raise ValueError('minutes cannot be negative') 
 billable = minutes - FREE_MINUTES
 if billable <= 0:
    return 0.0
 return min(round(billable * RATE_PER_MINUTE, 2), DAILY_CAP)
