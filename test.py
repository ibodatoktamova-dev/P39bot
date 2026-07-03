# import redis
# from json import dumps, loads
#
# rd = redis.Redis(decode_responses=True)
# data = {
#     "full_name" : "Ibodat",
#     "age" : 21
# }
#
# str_data = dumps(data)
# print(loads(rd.get("user")).get("full_name"))

import bcrypt

print(bcrypt.hashpw("4567".encode(), salt=bcrypt.gensalt()))




