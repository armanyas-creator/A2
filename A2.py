import random
from datetime import datetime,timedelta
start=datetime(2024,1,1)
end=datetime(2024,12,31)
seconds=int((end-start).total_seconds())
rand_sec=random.randint(0,seconds)
rand_datetime=start+timedelta(seconds=rand_sec)
print(rand_datetime)