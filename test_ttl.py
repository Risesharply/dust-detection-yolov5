

import numpy as np
ttl =3
location1=[[1,2,3,4],[3,4,5,2],[33,4,5,6],[3,4,2,7],[3,4,5,8]]
location =[[3,4,5,8]]
Ave =[]
for i in range(-1, -ttl - 1, -1):  # loop over last ttl positions of the tracked object
    if i < -len(location):  # no location history available
        break

    Ave.append(location[i])
print(Ave)
refer  = list(np.mean(Ave, axis=0))

print(refer)