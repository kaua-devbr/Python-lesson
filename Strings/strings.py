word = "amazing"

# Letra:   a  m  a  z  i  n  g
# Índice:  0  1  2  3  4  5  6


print(word[1:6:2]) #mzn
print(word[0:6:2]) #aai
print(word[0:4:2]) #aa

# Letra:   a   m   a   z   i   n   g
# Índice: -7  -6  -5  -4  -3  -2  -1


print(word[-7:-1]) #amazin
print(word[-7:-2]) #amazi
print(word[-5:4]) #az