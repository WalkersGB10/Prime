

x=int(input())

def primevalidate(n):
  total = 0
  for x in range(2, n):
    total += math.floor(math.floor(n/x)/(n/x))
  return(total)

def mynthprime(n):
  n+=1
  total = 1
  for i in range(1, n**2+1):
    subtotal = 1
    for j in range(1, i+1):
      if primevalidate(j) == 0:
        subtotal += 1
    y = (n / subtotal)
    y = y ** (1/n)
    total += math.floor(y)
  return total

P=mynthprime(3)
print(P)
